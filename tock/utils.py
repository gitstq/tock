#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tock - 工具函数模块
提供时间格式化、表格渲染等辅助功能
"""

from datetime import datetime, timedelta
from typing import Optional, List, Dict
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import box

console = Console()


def format_duration(seconds: int) -> str:
    """
    将秒数格式化为可读的时间字符串
    
    Args:
        seconds: 秒数
        
    Returns:
        格式化后的时间字符串，如 "2h 30m 15s"
    """
    if seconds < 0:
        return "0s"
    
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    
    parts = []
    if hours > 0:
        parts.append(f"{hours}h")
    if minutes > 0:
        parts.append(f"{minutes}m")
    if secs > 0 or not parts:
        parts.append(f"{secs}s")
    
    return " ".join(parts)


def format_duration_compact(seconds: int) -> str:
    """
    紧凑格式的时间显示
    
    Args:
        seconds: 秒数
        
    Returns:
        格式化后的时间字符串，如 "02:30:15"
    """
    if seconds < 0:
        return "00:00:00"
    
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def format_datetime(dt_str: str) -> str:
    """
    格式化日期时间字符串
    
    Args:
        dt_str: ISO格式的日期时间字符串
        
    Returns:
        格式化后的日期时间字符串
    """
    try:
        dt = datetime.fromisoformat(dt_str)
        return dt.strftime("%Y-%m-%d %H:%M")
    except:
        return dt_str


def format_date(dt_str: str) -> str:
    """
    格式化日期字符串
    
    Args:
        dt_str: ISO格式的日期时间字符串
        
    Returns:
        格式化后的日期字符串
    """
    try:
        dt = datetime.fromisoformat(dt_str)
        return dt.strftime("%Y-%m-%d")
    except:
        return dt_str


def get_relative_time(dt_str: str) -> str:
    """
    获取相对时间描述
    
    Args:
        dt_str: ISO格式的日期时间字符串
        
    Returns:
        相对时间描述，如 "2小时前"
    """
    try:
        dt = datetime.fromisoformat(dt_str)
        now = datetime.now()
        diff = now - dt
        
        if diff.days > 365:
            return f"{diff.days // 365}年前"
        elif diff.days > 30:
            return f"{diff.days // 30}个月前"
        elif diff.days > 0:
            return f"{diff.days}天前"
        elif diff.seconds > 3600:
            return f"{diff.seconds // 3600}小时前"
        elif diff.seconds > 60:
            return f"{diff.seconds // 60}分钟前"
        else:
            return "刚刚"
    except:
        return dt_str


def create_projects_table(projects: List[Dict]) -> Table:
    """
    创建项目列表表格
    
    Args:
        projects: 项目列表
        
    Returns:
        Rich Table对象
    """
    table = Table(
        title="📁 项目列表",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold cyan"
    )
    
    table.add_column("ID", style="dim", width=6)
    table.add_column("名称", style="bold")
    table.add_column("描述", style="italic")
    table.add_column("颜色", width=8)
    table.add_column("创建时间", style="dim")
    
    for project in projects:
        color_display = f"[{project.get('color', '#00FF00')}]■[/]"
        table.add_row(
            str(project.get('id', '-')),
            project.get('name', '-'),
            project.get('description', '-')[:30] + '...' if len(project.get('description', '')) > 30 else project.get('description', '-'),
            color_display,
            format_datetime(project.get('created_at', ''))
        )
    
    return table


def create_time_entries_table(entries: List[Dict], show_project: bool = True) -> Table:
    """
    创建时间记录表格
    
    Args:
        entries: 时间记录列表
        show_project: 是否显示项目列
        
    Returns:
        Rich Table对象
    """
    table = Table(
        title="⏱️ 时间记录",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold cyan"
    )
    
    table.add_column("ID", style="dim", width=6)
    if show_project:
        table.add_column("项目", style="bold")
    table.add_column("开始时间", style="dim")
    table.add_column("结束时间", style="dim")
    table.add_column("时长", style="bold green")
    table.add_column("备注")
    
    for entry in entries:
        duration = entry.get('duration', 0) or 0
        duration_str = format_duration(duration) if duration else "进行中..."
        
        row_data = [
            str(entry.get('id', '-')),
        ]
        
        if show_project:
            row_data.append(str(entry.get('project_id', '-')))
        
        row_data.extend([
            format_datetime(entry.get('start_time', '')),
            format_datetime(entry.get('end_time', '')) if entry.get('end_time') else "-",
            duration_str,
            entry.get('notes', '-')[:20] + '...' if len(entry.get('notes', '')) > 20 else entry.get('notes', '-')
        ])
        
        table.add_row(*row_data)
    
    return table


def create_summary_panel(total_seconds: int, entry_count: int, title: str = "📊 时间统计") -> Panel:
    """
    创建统计摘要面板
    
    Args:
        total_seconds: 总秒数
        entry_count: 记录数量
        title: 面板标题
        
    Returns:
        Rich Panel对象
    """
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    
    content = Text()
    content.append(f"总时长: ", style="bold")
    content.append(f"{format_duration(total_seconds)}\n", style="green bold")
    content.append(f"记录数: ", style="bold")
    content.append(f"{entry_count} 条", style="cyan")
    
    return Panel(content, title=title, border_style="blue")


def create_daily_chart(daily_data: List[Dict], width: int = 50) -> str:
    """
    创建每日时间柱状图
    
    Args:
        daily_data: 每日数据列表
        width: 图表宽度
        
    Returns:
        ASCII图表字符串
    """
    if not daily_data:
        return "暂无数据"
    
    # 反转数据，使最新的在右边
    daily_data = list(reversed(daily_data))
    
    max_seconds = max(item.get('total_seconds', 0) for item in daily_data) if daily_data else 1
    if max_seconds == 0:
        max_seconds = 1
    
    lines = []
    lines.append("📈 每日时间分布 (最近7天)")
    lines.append("")
    
    for item in daily_data:
        date = item.get('date', '')[-5:]  # 只显示月-日
        seconds = item.get('total_seconds', 0)
        hours = seconds / 3600
        bar_length = int((seconds / max_seconds) * (width - 15))
        bar = "█" * bar_length
        lines.append(f"{date} │{bar:<{width-15}}│ {hours:.1f}h")
    
    return "\n".join(lines)


def create_pomodoro_timer(minutes: int, break_minutes: int = 5) -> str:
    """
    创建番茄钟计时器显示
    
    Args:
        minutes: 工作分钟数
        break_minutes: 休息分钟数
        
    Returns:
        计时器显示字符串
    """
    work_seconds = minutes * 60
    break_seconds = break_minutes * 60
    
    return f"""
╔══════════════════════════════════════╗
║           🍅 番茄钟模式               ║
╠══════════════════════════════════════╣
║  工作时间: {format_duration_compact(work_seconds)}              ║
║  休息时间: {format_duration_compact(break_seconds)}              ║
╚══════════════════════════════════════╝
    """


def confirm_action(message: str) -> bool:
    """
    确认操作
    
    Args:
        message: 确认消息
        
    Returns:
        用户是否确认
    """
    response = console.input(f"[yellow]{message} (y/n): [/]").lower().strip()
    return response in ('y', 'yes', '是', '确认')


def print_success(message: str):
    """打印成功消息"""
    console.print(f"[green]✓[/] {message}")


def print_error(message: str):
    """打印错误消息"""
    console.print(f"[red]✗[/] {message}")


def print_warning(message: str):
    """打印警告消息"""
    console.print(f"[yellow]⚠[/] {message}")


def print_info(message: str):
    """打印信息消息"""
    console.print(f"[blue]ℹ[/] {message}")
