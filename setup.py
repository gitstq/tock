#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tock - 开发者命令行时间追踪工具
Setup configuration
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="tock-cli",
    version="1.0.0",
    author="Tock Team",
    author_email="tock@example.com",
    description="⏱️ A powerful command-line time tracking tool for developers",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/tock",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "click>=8.0.0",
        "rich>=13.0.0",
        "tabulate>=0.9.0",
        "python-dateutil>=2.8.0",
    ],
    entry_points={
        "console_scripts": [
            "tock=tock.cli:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
