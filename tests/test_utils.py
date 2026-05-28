#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tock - 工具函数测试
"""

import unittest
from datetime import datetime, timedelta

from tock.utils import (
    format_duration, format_duration_compact, format_datetime,
    get_relative_time
)


class TestUtils(unittest.TestCase):
    """工具函数测试"""
    
    def test_format_duration(self):
        """测试时间格式化"""
        self.assertEqual(format_duration(0), "0s")
        self.assertEqual(format_duration(30), "30s")
        self.assertEqual(format_duration(60), "1m")
        self.assertEqual(format_duration(90), "1m 30s")
        self.assertEqual(format_duration(3600), "1h")
        self.assertEqual(format_duration(3661), "1h 1m 1s")
        self.assertEqual(format_duration(7200), "2h")
    
    def test_format_duration_compact(self):
        """测试紧凑时间格式化"""
        self.assertEqual(format_duration_compact(0), "00:00:00")
        self.assertEqual(format_duration_compact(3661), "01:01:01")
        self.assertEqual(format_duration_compact(7200), "02:00:00")
    
    def test_format_datetime(self):
        """测试日期时间格式化"""
        dt_str = "2025-01-15T14:30:00"
        result = format_datetime(dt_str)
        self.assertEqual(result, "2025-01-15 14:30")
    
    def test_get_relative_time(self):
        """测试相对时间获取"""
        # 刚刚
        now = datetime.now().isoformat()
        self.assertEqual(get_relative_time(now), "刚刚")
        
        # 无效输入
        self.assertEqual(get_relative_time("invalid"), "invalid")


if __name__ == '__main__':
    unittest.main()
