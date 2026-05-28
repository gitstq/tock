#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tock - 数据库管理模块
处理SQLite数据库的创建、连接和所有CRUD操作
"""

import sqlite3
import os
import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple
from pathlib import Path


class Database:
    """SQLite数据库管理类"""
    
    def __init__(self, db_path: Optional[str] = None):
        """
        初始化数据库连接
        
        Args:
            db_path: 数据库文件路径，默认为用户主目录下的.tock/tock.db
        """
        if db_path is None:
            home_dir = Path.home()
            tock_dir = home_dir / ".tock"
            tock_dir.mkdir(exist_ok=True)
            self.db_path = str(tock_dir / "tock.db")
        else:
            self.db_path = db_path
            # 确保目录存在
            os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        self._init_database()
    
    def _get_connection(self) -> sqlite3.Connection:
        """获取数据库连接"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def _init_database(self):
        """初始化数据库表结构"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # 创建项目表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                description TEXT,
                color TEXT DEFAULT '#00FF00',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # 创建任务表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER,
                name TEXT NOT NULL,
                description TEXT,
                tags TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE SET NULL
            )
        """)
        
        # 创建时间记录表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS time_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id INTEGER,
                project_id INTEGER,
                start_time TIMESTAMP NOT NULL,
                end_time TIMESTAMP,
                duration INTEGER,
                notes TEXT,
                FOREIGN KEY (task_id) REFERENCES tasks(id) ON DELETE SET NULL,
                FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE SET NULL
            )
        """)
        
        # 创建标签表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tags (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                color TEXT DEFAULT '#FFFFFF',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # 创建索引
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_time_entries_start ON time_entries(start_time)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_time_entries_project ON time_entries(project_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_time_entries_task ON time_entries(task_id)")
        
        conn.commit()
        conn.close()
    
    # ========== 项目操作 ==========
    
    def create_project(self, name: str, description: str = "", color: str = "#00FF00") -> int:
        """创建新项目"""
        conn = self._get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO projects (name, description, color) VALUES (?, ?, ?)",
                (name, description, color)
            )
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            return -1  # 项目已存在
        finally:
            conn.close()
    
    def get_project(self, project_id: int) -> Optional[Dict]:
        """获取项目详情"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM projects WHERE id = ?", (project_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def get_project_by_name(self, name: str) -> Optional[Dict]:
        """通过名称获取项目"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM projects WHERE name = ?", (name,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def list_projects(self) -> List[Dict]:
        """列出所有项目"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM projects ORDER BY created_at DESC")
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def update_project(self, project_id: int, **kwargs) -> bool:
        """更新项目信息"""
        allowed_fields = ['name', 'description', 'color']
        updates = {k: v for k, v in kwargs.items() if k in allowed_fields}
        
        if not updates:
            return False
        
        conn = self._get_connection()
        cursor = conn.cursor()
        
        set_clause = ", ".join([f"{k} = ?" for k in updates.keys()])
        values = list(updates.values()) + [project_id]
        
        cursor.execute(f"UPDATE projects SET {set_clause} WHERE id = ?", values)
        conn.commit()
        success = cursor.rowcount > 0
        conn.close()
        return success
    
    def delete_project(self, project_id: int) -> bool:
        """删除项目"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM projects WHERE id = ?", (project_id,))
        conn.commit()
        success = cursor.rowcount > 0
        conn.close()
        return success
    
    # ========== 任务操作 ==========
    
    def create_task(self, name: str, project_id: Optional[int] = None, 
                    description: str = "", tags: str = "") -> int:
        """创建新任务"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO tasks (name, project_id, description, tags) VALUES (?, ?, ?, ?)",
            (name, project_id, description, tags)
        )
        conn.commit()
        task_id = cursor.lastrowid
        conn.close()
        return task_id
    
    def get_task(self, task_id: int) -> Optional[Dict]:
        """获取任务详情"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def list_tasks(self, project_id: Optional[int] = None) -> List[Dict]:
        """列出任务"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        if project_id:
            cursor.execute(
                "SELECT * FROM tasks WHERE project_id = ? ORDER BY created_at DESC",
                (project_id,)
            )
        else:
            cursor.execute("SELECT * FROM tasks ORDER BY created_at DESC")
        
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def delete_task(self, task_id: int) -> bool:
        """删除任务"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        success = cursor.rowcount > 0
        conn.close()
        return success
    
    # ========== 时间记录操作 ==========
    
    def start_timer(self, project_id: Optional[int] = None, 
                    task_id: Optional[int] = None, notes: str = "") -> int:
        """开始计时"""
        # 先停止当前运行的计时器
        self.stop_current_timer()
        
        conn = self._get_connection()
        cursor = conn.cursor()
        now = datetime.now().isoformat()
        
        cursor.execute(
            "INSERT INTO time_entries (project_id, task_id, start_time, notes) VALUES (?, ?, ?, ?)",
            (project_id, task_id, now, notes)
        )
        conn.commit()
        entry_id = cursor.lastrowid
        conn.close()
        return entry_id
    
    def stop_current_timer(self) -> Optional[Dict]:
        """停止当前运行的计时器"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # 查找正在运行的计时器
        cursor.execute(
            "SELECT * FROM time_entries WHERE end_time IS NULL ORDER BY start_time DESC LIMIT 1"
        )
        row = cursor.fetchone()
        
        if row:
            entry_id = row['id']
            end_time = datetime.now()
            start_time = datetime.fromisoformat(row['start_time'])
            duration = int((end_time - start_time).total_seconds())
            
            cursor.execute(
                "UPDATE time_entries SET end_time = ?, duration = ? WHERE id = ?",
                (end_time.isoformat(), duration, entry_id)
            )
            conn.commit()
            
            cursor.execute("SELECT * FROM time_entries WHERE id = ?", (entry_id,))
            updated_row = cursor.fetchone()
            conn.close()
            return dict(updated_row)
        
        conn.close()
        return None
    
    def get_current_timer(self) -> Optional[Dict]:
        """获取当前运行的计时器"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM time_entries WHERE end_time IS NULL ORDER BY start_time DESC LIMIT 1"
        )
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def get_time_entries(self, project_id: Optional[int] = None,
                         start_date: Optional[str] = None,
                         end_date: Optional[str] = None,
                         limit: int = 100) -> List[Dict]:
        """获取时间记录列表"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        query = "SELECT * FROM time_entries WHERE 1=1"
        params = []
        
        if project_id:
            query += " AND project_id = ?"
            params.append(project_id)
        
        if start_date:
            query += " AND start_time >= ?"
            params.append(start_date)
        
        if end_date:
            query += " AND start_time <= ?"
            params.append(end_date)
        
        query += " ORDER BY start_time DESC LIMIT ?"
        params.append(limit)
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def get_total_time(self, project_id: Optional[int] = None,
                       start_date: Optional[str] = None,
                       end_date: Optional[str] = None) -> int:
        """获取总时间（秒）"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        query = "SELECT SUM(duration) FROM time_entries WHERE duration IS NOT NULL"
        params = []
        
        if project_id:
            query += " AND project_id = ?"
            params.append(project_id)
        
        if start_date:
            query += " AND start_time >= ?"
            params.append(start_date)
        
        if end_date:
            query += " AND start_time <= ?"
            params.append(end_date)
        
        cursor.execute(query, params)
        result = cursor.fetchone()[0]
        conn.close()
        return result or 0
    
    def get_daily_summary(self, days: int = 7) -> List[Dict]:
        """获取每日时间汇总"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        query = """
            SELECT 
                DATE(start_time) as date,
                SUM(duration) as total_seconds,
                COUNT(*) as entry_count
            FROM time_entries
            WHERE duration IS NOT NULL
            AND start_time >= DATE('now', '-{} days')
            GROUP BY DATE(start_time)
            ORDER BY date DESC
        """.format(days)
        
        cursor.execute(query)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def get_project_summary(self, days: int = 30) -> List[Dict]:
        """获取项目时间汇总"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        query = """
            SELECT 
                p.id,
                p.name,
                p.color,
                SUM(t.duration) as total_seconds,
                COUNT(t.id) as entry_count
            FROM projects p
            LEFT JOIN time_entries t ON p.id = t.project_id
            WHERE t.duration IS NOT NULL
            AND t.start_time >= DATE('now', '-{} days')
            GROUP BY p.id
            ORDER BY total_seconds DESC
        """.format(days)
        
        cursor.execute(query)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def delete_time_entry(self, entry_id: int) -> bool:
        """删除时间记录"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM time_entries WHERE id = ?", (entry_id,))
        conn.commit()
        success = cursor.rowcount > 0
        conn.close()
        return success
