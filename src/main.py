#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动生成菜单器 - 主程序入口
根据金额快速生成菜单，用于饭店代开发票时的菜单凑菜需求
"""

import tkinter as tk
from tkinter import messagebox
import sys
import os

# 添加项目根目录到 Python 路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gui.main_window import MainWindow

def main():
    """主函数"""
    try:
        # 创建主窗口
        root = tk.Tk()
        root.title("自动生成菜单器")
        root.geometry("800x600")
        
        # 设置窗口图标（如果有的话）
        # root.iconbitmap('icon.ico')
        
        # 创建主应用
        app = MainWindow(root)
        
        # 启动主循环
        root.mainloop()
        
    except Exception as e:
        messagebox.showerror("错误", f"程序启动失败：{str(e)}")
        print(f"错误详情：{e}")

if __name__ == "__main__":
    main()
