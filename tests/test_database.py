#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tock - 数据库测试
"""

import unittest
import os
import tempfile
from datetime import datetime, timedelta

from tock.database import Database


class TestDatabase(unittest.TestCase):
    """数据库功能测试"""
    
    def setUp(self):
        """测试前准备"""
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "test.db")
        self.db = Database(self.db_path)
    
    def tearDown(self):
        """测试后清理"""
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
        os.rmdir(self.temp_dir)
    
    def test_create_project(self):
        """测试创建项目"""
        project_id = self.db.create_project("TestProject", "Test Description", "#FF0000")
        self.assertGreater(project_id, 0)
        
        # 验证项目创建成功
        project = self.db.get_project(project_id)
        self.assertIsNotNone(project)
        self.assertEqual(project['name'], "TestProject")
        self.assertEqual(project['description'], "Test Description")
        self.assertEqual(project['color'], "#FF0000")
    
    def test_create_duplicate_project(self):
        """测试创建重复项目"""
        self.db.create_project("DuplicateProject")
        result = self.db.create_project("DuplicateProject")
        self.assertEqual(result, -1)  # 应该返回-1表示已存在
    
    def test_get_project_by_name(self):
        """测试通过名称获取项目"""
        self.db.create_project("NamedProject", "Description")
        project = self.db.get_project_by_name("NamedProject")
        self.assertIsNotNone(project)
        self.assertEqual(project['name'], "NamedProject")
    
    def test_list_projects(self):
        """测试列出项目"""
        self.db.create_project("Project1")
        self.db.create_project("Project2")
        projects = self.db.list_projects()
        self.assertEqual(len(projects), 2)
    
    def test_delete_project(self):
        """测试删除项目"""
        project_id = self.db.create_project("ToDelete")
        result = self.db.delete_project(project_id)
        self.assertTrue(result)
        
        project = self.db.get_project(project_id)
        self.assertIsNone(project)
    
    def test_create_task(self):
        """测试创建任务"""
        project_id = self.db.create_project("TaskProject")
        task_id = self.db.create_task("TestTask", project_id, "Task Description")
        self.assertGreater(task_id, 0)
        
        task = self.db.get_task(task_id)
        self.assertIsNotNone(task)
        self.assertEqual(task['name'], "TestTask")
    
    def test_timer_start_stop(self):
        """测试计时器启动和停止"""
        project_id = self.db.create_project("TimerProject")
        
        # 开始计时
        entry_id = self.db.start_timer(project_id=project_id, notes="Test timer")
        self.assertGreater(entry_id, 0)
        
        # 检查当前计时器
        current = self.db.get_current_timer()
        self.assertIsNotNone(current)
        self.assertEqual(current['id'], entry_id)
        
        # 停止计时
        stopped = self.db.stop_current_timer()
        self.assertIsNotNone(stopped)
        self.assertIsNotNone(stopped['end_time'])
        self.assertIsNotNone(stopped['duration'])
        self.assertGreater(stopped['duration'], 0)
    
    def test_get_time_entries(self):
        """测试获取时间记录"""
        project_id = self.db.create_project("EntryProject")
        
        # 创建几条记录
        entry1 = self.db.start_timer(project_id=project_id)
        self.db.stop_current_timer()
        
        entry2 = self.db.start_timer(project_id=project_id)
        self.db.stop_current_timer()
        
        entries = self.db.get_time_entries(project_id=project_id)
        self.assertEqual(len(entries), 2)
    
    def test_get_total_time(self):
        """测试获取总时间"""
        project_id = self.db.create_project("TotalTimeProject")
        
        # 创建记录
        self.db.start_timer(project_id=project_id)
        import time
        time.sleep(1)  # 等待1秒
        self.db.stop_current_timer()
        
        total = self.db.get_total_time(project_id=project_id)
        self.assertGreaterEqual(total, 1)


if __name__ == '__main__':
    unittest.main()
