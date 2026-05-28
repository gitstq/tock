#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tock - 命令行接口模块
提供所有CLI命令的定义和实现
"""

import click
import sys
import json
from datetime import datetime, timedelta
from typing import Optional

from .database import Database
from rich.table import Table
from .utils import (
    format_duration, format_duration_compact, format_datetime, format_date,
    get_relative_time, create_projects_table, create_time_entries_table,
    create_summary_panel, create_daily_chart, confirm_action,
    print_success, print_error, print_warning, print_info, console
)


# 创建数据库实例
def get_db():
    """获取数据库实例"""
    return Database()


@click.group()
@click.version_option(version="1.0.0", prog_name="tock")
def cli():
    """
    ⏱️ Tock - 开发者命令行时间追踪工具
    
    轻松追踪你的工作时间，提高生产力！
    
    示例:
        tock start --project "MyProject"    # 开始计时
        tock stop                           # 停止计时
        tock status                         # 查看当前状态
        tock report                         # 生成时间报告
    """
    pass


# ========== 项目命令 ==========

@cli.group()
def project():
    """📁 项目管理命令"""
    pass


@project.command(name="add")
@click.option("--name", "-n", required=True, help="项目名称")
@click.option("--description", "-d", default="", help="项目描述")
@click.option("--color", "-c", default="#00FF00", help="项目颜色 (HEX格式)")
def project_add(name: str, description: str, color: str):
    """添加新项目"""
    db = get_db()
    
    # 检查项目是否已存在
    existing = db.get_project_by_name(name)
    if existing:
        print_error(f"项目 '{name}' 已存在！")
        sys.exit(1)
    
    project_id = db.create_project(name, description, color)
    if project_id > 0:
        print_success(f"项目 '{name}' 创建成功！ (ID: {project_id})")
    else:
        print_error("创建项目失败！")
        sys.exit(1)


@project.command(name="list")
@click.option("--json", "output_json", is_flag=True, help="以JSON格式输出")
def project_list(output_json: bool):
    """列出所有项目"""
    db = get_db()
    projects = db.list_projects()
    
    if not projects:
        print_info("暂无项目，使用 'tock project add' 创建")
        return
    
    if output_json:
        click.echo(json.dumps(projects, indent=2, ensure_ascii=False))
    else:
        table = create_projects_table(projects)
        console.print(table)


@project.command(name="delete")
@click.argument("project_id", type=int)
@click.option("--yes", "-y", is_flag=True, help="跳过确认")
def project_delete(project_id: int, yes: bool):
    """删除项目"""
    db = get_db()
    
    project = db.get_project(project_id)
    if not project:
        print_error(f"项目 ID {project_id} 不存在！")
        sys.exit(1)
    
    if not yes:
        if not confirm_action(f"确定要删除项目 '{project['name']}' 吗？"):
            print_info("操作已取消")
            return
    
    if db.delete_project(project_id):
        print_success(f"项目 '{project['name']}' 已删除")
    else:
        print_error("删除失败！")
        sys.exit(1)


# ========== 计时命令 ==========

@cli.command()
@click.option("--project", "-p", help="项目名称或ID")
@click.option("--task", "-t", help="任务名称")
@click.option("--notes", "-n", default="", help="备注信息")
def start(project: Optional[str], task: Optional[str], notes: str):
    """
    ▶️ 开始计时
    
    示例:
        tock start                          # 开始一个通用计时
        tock start -p "MyProject"           # 为指定项目开始计时
        tock start -p "MyProject" -t "Bug修复" -n "修复登录问题"
    """
    db = get_db()
    
    project_id = None
    task_id = None
    
    # 解析项目
    if project:
        # 尝试作为ID解析
        try:
            project_id = int(project)
            p = db.get_project(project_id)
            if not p:
                print_error(f"项目 ID {project_id} 不存在！")
                sys.exit(1)
            project_name = p['name']
        except ValueError:
            # 作为名称解析
            p = db.get_project_by_name(project)
            if p:
                project_id = p['id']
                project_name = p['name']
            else:
                # 自动创建项目
                project_id = db.create_project(project)
                project_name = project
                print_info(f"自动创建项目: {project}")
    else:
        project_name = "通用"
    
    # 创建任务
    if task:
        task_id = db.create_task(task, project_id)
        task_name = task
    else:
        task_name = "默认任务"
    
    # 停止当前计时器
    current = db.get_current_timer()
    if current:
        stopped = db.stop_current_timer()
        if stopped:
            duration = stopped.get('duration', 0)
            print_info(f"已停止之前的计时: {format_duration(duration)}")
    
    # 开始新计时
    entry_id = db.start_timer(project_id, task_id, notes)
    
    console.print()
    console.print("╔══════════════════════════════════════╗")
    console.print("║        ⏱️ 计时器已启动               ║")
    console.print("╠══════════════════════════════════════╣")
    console.print(f"║ 项目: {project_name:<28} ║")
    console.print(f"║ 任务: {task_name:<28} ║")
    if notes:
        console.print(f"║ 备注: {notes[:28]:<28} ║")
    console.print("╚══════════════════════════════════════╝")
    console.print()
    print_success(f"计时开始！使用 'tock stop' 停止计时")


@cli.command()
def stop():
    """
    ⏹️ 停止计时
    
    停止当前运行的计时器并显示本次计时结果
    """
    db = get_db()
    
    current = db.get_current_timer()
    if not current:
        print_warning("没有正在运行的计时器")
        return
    
    stopped = db.stop_current_timer()
    if stopped:
        duration = stopped.get('duration', 0)
        start_time = stopped.get('start_time', '')
        
        console.print()
        console.print("╔══════════════════════════════════════╗")
        console.print("║        ⏹️ 计时器已停止               ║")
        console.print("╠══════════════════════════════════════╣")
        console.print(f"║ 开始时间: {format_datetime(start_time):<22} ║")
        console.print(f"║ 本次时长: {format_duration(duration):<22} ║")
        console.print("╚══════════════════════════════════════╝")
        console.print()
        print_success(f"本次计时: {format_duration(duration)}")
    else:
        print_error("停止计时失败！")
        sys.exit(1)


@cli.command()
def status():
    """
    📊 查看当前状态
    
    显示当前是否有正在运行的计时器
    """
    db = get_db()
    
    current = db.get_current_timer()
    if current:
        start_time = datetime.fromisoformat(current['start_time'])
        elapsed = int((datetime.now() - start_time).total_seconds())
        
        console.print()
        console.print("╔══════════════════════════════════════╗")
        console.print("║      ⏱️ 计时器运行中...              ║")
        console.print("╠══════════════════════════════════════╣")
        console.print(f"║ 已运行: {format_duration_compact(elapsed):<24} ║")
        console.print(f"║ 开始于: {get_relative_time(current['start_time']):<24} ║")
        console.print("╚══════════════════════════════════════╝")
        console.print()
        print_info("使用 'tock stop' 停止计时")
    else:
        console.print()
        console.print("╔══════════════════════════════════════╗")
        console.print("║      💤 暂无运行中的计时器           ║")
        console.print("╚══════════════════════════════════════╝")
        console.print()
        print_info("使用 'tock start' 开始计时")


# ========== 报告命令 ==========

@cli.group()
def report():
    """📈 生成时间报告"""
    pass


@report.command(name="daily")
@click.option("--days", "-d", default=7, help="显示天数")
def report_daily(days: int):
    """每日时间报告"""
    db = get_db()
    daily_data = db.get_daily_summary(days)
    
    if not daily_data:
        print_info("暂无数据")
        return
    
    chart = create_daily_chart(daily_data)
    console.print()
    console.print(chart)
    console.print()
    
    # 显示详细表格
    table = Table(title=f"📅 最近{days}天统计")
    table.add_column("日期", style="cyan")
    table.add_column("总时长", style="green")
    table.add_column("记录数", style="dim")
    
    total_seconds = 0
    for item in daily_data:
        seconds = item.get('total_seconds', 0)
        total_seconds += seconds
        table.add_row(
            item.get('date', '-'),
            format_duration(seconds),
            str(item.get('entry_count', 0))
        )
    
    console.print(table)
    console.print()
    console.print(f"[bold]总计: {format_duration(total_seconds)}[/]")


@report.command(name="project")
@click.option("--days", "-d", default=30, help="统计天数")
def report_project(days: int):
    """项目时间报告"""
    db = get_db()
    project_data = db.get_project_summary(days)
    
    if not project_data:
        print_info("暂无数据")
        return
    
    from rich.table import Table
    table = Table(title=f"📁 项目统计 (最近{days}天)")
    table.add_column("项目", style="bold")
    table.add_column("总时长", style="green")
    table.add_column("记录数", style="dim")
    table.add_column("占比", style="cyan")
    
    total_seconds = sum(p.get('total_seconds', 0) or 0 for p in project_data)
    
    for item in project_data:
        seconds = item.get('total_seconds', 0) or 0
        percentage = (seconds / total_seconds * 100) if total_seconds > 0 else 0
        color = item.get('color', '#00FF00')
        
        table.add_row(
            f"[{color}]●[/] {item.get('name', '-')}",
            format_duration(seconds),
            str(item.get('entry_count', 0)),
            f"{percentage:.1f}%"
        )
    
    console.print()
    console.print(table)
    console.print()
    console.print(f"[bold]总计: {format_duration(total_seconds)}[/]")


@report.command(name="entries")
@click.option("--project", "-p", help="过滤项目")
@click.option("--limit", "-l", default=20, help="显示条数")
def report_entries(project: Optional[str], limit: int):
    """查看时间记录详情"""
    db = get_db()
    
    project_id = None
    if project:
        try:
            project_id = int(project)
        except ValueError:
            p = db.get_project_by_name(project)
            if p:
                project_id = p['id']
            else:
                print_error(f"项目 '{project}' 不存在！")
                sys.exit(1)
    
    entries = db.get_time_entries(project_id=project_id, limit=limit)
    
    if not entries:
        print_info("暂无时间记录")
        return
    
    table = create_time_entries_table(entries, show_project=(project is None))
    console.print()
    console.print(table)


# ========== 导出命令 ==========

@cli.command()
@click.option("--format", "output_format", type=click.Choice(['json', 'csv']), 
              default='json', help="导出格式")
@click.option("--output", "-o", required=True, help="输出文件路径")
@click.option("--start-date", help="开始日期 (YYYY-MM-DD)")
@click.option("--end-date", help="结束日期 (YYYY-MM-DD)")
def export(output_format: str, output: str, start_date: Optional[str], 
           end_date: Optional[str]):
    """
    📤 导出时间记录
    
    将时间记录导出为JSON或CSV格式
    
    示例:
        tock export -o report.json
        tock export --format csv -o report.csv --start-date 2025-01-01
    """
    db = get_db()
    entries = db.get_time_entries(start_date=start_date, end_date=end_date, limit=10000)
    
    if not entries:
        print_warning("没有数据可导出")
        return
    
    if output_format == 'json':
        with open(output, 'w', encoding='utf-8') as f:
            json.dump(entries, f, indent=2, ensure_ascii=False)
    else:  # csv
        import csv
        with open(output, 'w', newline='', encoding='utf-8') as f:
            if entries:
                writer = csv.DictWriter(f, fieldnames=entries[0].keys())
                writer.writeheader()
                writer.writerows(entries)
    
    print_success(f"已导出 {len(entries)} 条记录到: {output}")


# ========== 番茄钟命令 ==========

@cli.command()
@click.option("--work", "-w", default=25, help="工作时长（分钟）")
@click.option("--break", "break_time", default=5, help="休息时长（分钟）")
def pomodoro(work: int, break_time: int):
    """
    🍅 番茄钟模式
    
    使用番茄工作法提高专注力
    
    示例:
        tock pomodoro              # 默认25分钟工作+5分钟休息
        tock pomodoro -w 50 -b 10  # 50分钟工作+10分钟休息
    """
    from .utils import create_pomodoro_timer
    
    console.print()
    console.print(create_pomodoro_timer(work, break_time))
    console.print()
    print_info("番茄钟功能将在后续版本中添加倒计时支持")
    print_info("现在你可以使用 'tock start' 和 'tock stop' 手动追踪时间")


# ========== 主入口 ==========

def main():
    """CLI入口函数"""
    cli()


if __name__ == '__main__':
    main()
