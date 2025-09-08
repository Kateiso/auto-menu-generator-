#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
启动脚本
直接运行此文件即可启动自动生成菜单器
"""

import sys
import os

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from main import main
    main()
except ImportError as e:
    print(f"导入错误：{e}")
    print("请确保所有依赖模块都已创建")
except Exception as e:
    print(f"启动失败：{e}")
