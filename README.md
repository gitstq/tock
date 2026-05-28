# ⏱️ Tock - 开发者命令行时间追踪工具

<div align="center">

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0.0-orange.svg)](https://github.com/yourusername/tock)

**[简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)**

</div>

---

## 简体中文

### 🎉 项目介绍

**Tock** 是一款专为开发者设计的命令行时间追踪工具，帮助你轻松记录工作时间、提高生产力。

在软件开发过程中，准确追踪时间对于项目管理和效率提升至关重要。Tock 提供了简洁优雅的命令行界面，让你无需离开终端就能完成所有时间追踪操作。

**灵感来源**: 受 GitHub Trending 上的命令行工具启发，我们独立开发了这款时间追踪工具，专注于解决开发者的时间管理痛点。

### ✨ 核心特性

- 🚀 **极简设计** - 简洁优雅的命令行界面，无需学习成本
- 📁 **项目管理** - 支持多项目管理，轻松切换不同工作上下文
- ⏱️ **实时计时** - 一键开始/停止计时，实时显示运行状态
- 📊 **丰富报告** - 生成每日、项目维度的详细时间报告
- 🍅 **番茄钟** - 内置番茄工作法支持，提升专注力
- 📤 **数据导出** - 支持 JSON/CSV 格式导出，方便数据分析
- 🎨 **美观输出** - 使用 Rich 库渲染精美的终端表格和图表
- 💾 **本地存储** - SQLite 本地存储，数据安全可靠

### 🚀 快速开始

#### 环境要求

- Python 3.8 或更高版本
- pip 包管理器

#### 安装

```bash
# 使用 pip 安装
pip install tock-cli

# 或从源码安装
git clone https://github.com/yourusername/tock.git
cd tock
pip install -e .
```

#### 基本使用

```bash
# 创建项目
tock project add --name "MyProject" --description "我的项目"

# 开始计时
tock start --project "MyProject" --notes "开发新功能"

# 查看当前状态
tock status

# 停止计时
tock stop

# 生成报告
tock report daily
tock report project
```

### 📖 详细使用指南

#### 项目管理

```bash
# 列出所有项目
tock project list

# 添加项目
tock project add -n "ProjectName" -d "描述" -c "#FF5733"

# 删除项目
tock project delete 1
```

#### 计时功能

```bash
# 开始计时（通用）
tock start

# 为指定项目计时
tock start -p "MyProject"

# 带备注的计时
tock start -p "MyProject" -n "修复Bug"

# 停止当前计时
tock stop

# 查看运行状态
tock status
```

#### 报告生成

```bash
# 每日报告（最近7天）
tock report daily

# 指定天数的报告
tock report daily -d 14

# 项目统计报告
tock report project

# 查看时间记录详情
tock report entries -l 50
```

#### 数据导出

```bash
# 导出为 JSON
tock export -o report.json

# 导出为 CSV
tock export --format csv -o report.csv

# 导出指定日期范围
tock export -o report.json --start-date 2025-01-01 --end-date 2025-01-31
```

#### 番茄钟模式

```bash
# 标准番茄钟（25分钟工作 + 5分钟休息）
tock pomodoro

# 自定义时长
tock pomodoro -w 50 -b 10
```

### 💡 设计思路与迭代规划

#### 设计理念

Tock 遵循 Unix 哲学：做一件事，并把它做好。我们专注于时间追踪这个核心功能，提供简洁而强大的命令行体验。

#### 技术选型

- **Click**: 强大的命令行框架，支持参数解析和命令组织
- **Rich**: 现代化的终端渲染库，提供美观的输出
- **SQLite**: 轻量级本地数据库，无需额外配置

#### 后续迭代计划

- [ ] 支持数据同步到云端
- [ ] 添加 Web 界面查看统计
- [ ] 集成主流 IDE 插件
- [ ] 支持团队协作功能
- [ ] 添加更多图表类型

### 📦 打包与部署

#### 本地开发

```bash
# 克隆仓库
git clone https://github.com/yourusername/tock.git
cd tock

# 安装开发依赖
make install-dev

# 运行测试
make test

# 代码检查
make lint
```

#### 构建分发包

```bash
make build
```

### 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

### 📄 开源协议

本项目采用 [MIT](LICENSE) 协议开源。

---

## 繁體中文

### 🎉 專案介紹

**Tock** 是一款專為開發者設計的命令列時間追蹤工具，幫助你輕鬆記錄工作時間、提高生產力。

在軟體開發過程中，準確追蹤時間對於專案管理和效率提升至關重要。Tock 提供了簡潔優雅的命令列介面，讓你無需離開終端就能完成所有時間追蹤操作。

### ✨ 核心特性

- 🚀 **極簡設計** - 簡潔優雅的命令列介面，無需學習成本
- 📁 **專案管理** - 支援多專案管理，輕鬆切換不同工作上下文
- ⏱️ **即時計時** - 一鍵開始/停止計時，即時顯示運行狀態
- 📊 **豐富報告** - 生成每日、專案維度的詳細時間報告
- 🍅 **番茄鐘** - 內建番茄工作法支援，提升專注力
- 📤 **資料匯出** - 支援 JSON/CSV 格式匯出，方便資料分析
- 🎨 **美觀輸出** - 使用 Rich 庫渲染精美的終端表格和圖表
- 💾 **本地儲存** - SQLite 本地儲存，資料安全可靠

### 🚀 快速開始

#### 環境要求

- Python 3.8 或更高版本
- pip 套件管理器

#### 安裝

```bash
pip install tock-cli
```

#### 基本使用

```bash
# 建立專案
tock project add --name "MyProject" --description "我的專案"

# 開始計時
tock start --project "MyProject" --notes "開發新功能"

# 查看目前狀態
tock status

# 停止計時
tock stop

# 生成報告
tock report daily
```

### 📖 詳細使用指南

請參考簡體中文版本的詳細文檔，所有功能使用方式相同。

### 📄 開源協議

本專案採用 [MIT](LICENSE) 協議開源。

---

## English

### 🎉 Introduction

**Tock** is a powerful command-line time tracking tool designed specifically for developers to help you easily record work hours and boost productivity.

Accurate time tracking is crucial for project management and efficiency improvement in software development. Tock provides a clean and elegant command-line interface that allows you to complete all time tracking operations without leaving your terminal.

**Inspiration**: Inspired by command-line tools on GitHub Trending, we independently developed this time tracking tool, focusing on solving developers' time management pain points.

### ✨ Core Features

- 🚀 **Minimal Design** - Clean and elegant CLI with zero learning curve
- 📁 **Project Management** - Support multiple projects, easily switch contexts
- ⏱️ **Real-time Tracking** - One-click start/stop with real-time status display
- 📊 **Rich Reports** - Generate detailed daily and project-based time reports
- 🍅 **Pomodoro** - Built-in Pomodoro technique support for better focus
- 📤 **Data Export** - Export to JSON/CSV formats for easy data analysis
- 🎨 **Beautiful Output** - Rich library renders beautiful terminal tables and charts
- 💾 **Local Storage** - SQLite local storage, safe and reliable data

### 🚀 Quick Start

#### Requirements

- Python 3.8 or higher
- pip package manager

#### Installation

```bash
# Install via pip
pip install tock-cli

# Or install from source
git clone https://github.com/yourusername/tock.git
cd tock
pip install -e .
```

#### Basic Usage

```bash
# Create a project
tock project add --name "MyProject" --description "My awesome project"

# Start tracking
tock start --project "MyProject" --notes "Working on new feature"

# Check current status
tock status

# Stop tracking
tock stop

# Generate reports
tock report daily
tock report project
```

### 📖 Detailed Usage Guide

#### Project Management

```bash
# List all projects
tock project list

# Add a project
tock project add -n "ProjectName" -d "Description" -c "#FF5733"

# Delete a project
tock project delete 1
```

#### Time Tracking

```bash
# Start tracking (general)
tock start

# Track for specific project
tock start -p "MyProject"

# Track with notes
tock start -p "MyProject" -n "Fixing bug #123"

# Stop current tracking
tock stop

# Check running status
tock status
```

#### Report Generation

```bash
# Daily report (last 7 days)
tock report daily

# Report for specific days
tock report daily -d 14

# Project statistics
tock report project

# View time entries
tock report entries -l 50
```

#### Data Export

```bash
# Export to JSON
tock export -o report.json

# Export to CSV
tock export --format csv -o report.csv

# Export date range
tock export -o report.json --start-date 2025-01-01 --end-date 2025-01-31
```

#### Pomodoro Mode

```bash
# Standard Pomodoro (25 min work + 5 min break)
tock pomodoro

# Custom duration
tock pomodoro -w 50 -b 10
```

### 💡 Design Philosophy & Roadmap

#### Design Philosophy

Tock follows the Unix philosophy: do one thing and do it well. We focus on the core time tracking functionality, providing a simple yet powerful command-line experience.

#### Tech Stack

- **Click**: Powerful CLI framework for argument parsing and command organization
- **Rich**: Modern terminal rendering library for beautiful output
- **SQLite**: Lightweight local database, no additional configuration needed

#### Roadmap

- [ ] Cloud data synchronization
- [ ] Web interface for statistics
- [ ] IDE plugin integration
- [ ] Team collaboration features
- [ ] More chart types

### 📦 Packaging & Deployment

#### Local Development

```bash
# Clone repository
git clone https://github.com/yourusername/tock.git
cd tock

# Install dev dependencies
make install-dev

# Run tests
make test

# Code linting
make lint
```

#### Build Distribution

```bash
make build
```

### 🤝 Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Create a Pull Request

### 📄 License

This project is licensed under the [MIT](LICENSE) License.

---

<div align="center">

**Made with ❤️ for developers**

[⬆ Back to Top](#-tock---开发者命令行时间追踪工具)

</div>
