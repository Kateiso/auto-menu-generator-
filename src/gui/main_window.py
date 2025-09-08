#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主窗口界面
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import json
import os

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.target_amount = tk.DoubleVar()
        self.generated_menu = []
        self.dishes_database = []
        
        # 初始化界面
        self.init_ui()
        self.load_dishes_database()
        
    def init_ui(self):
        """初始化用户界面"""
        # 设置窗口样式
        self.root.configure(bg='#f0f0f0')
        
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 标题
        title_label = ttk.Label(main_frame, text="自动生成菜单器", 
                               font=('Arial', 20, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # 金额输入区域
        amount_frame = ttk.LabelFrame(main_frame, text="输入目标金额", padding="10")
        amount_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        ttk.Label(amount_frame, text="目标金额 (元):").grid(row=0, column=0, padx=(0, 10))
        amount_entry = ttk.Entry(amount_frame, textvariable=self.target_amount, 
                                font=('Arial', 14), width=15)
        amount_entry.grid(row=0, column=1, padx=(0, 10))
        amount_entry.focus()
        
        # 生成按钮
        generate_btn = ttk.Button(amount_frame, text="生成菜单", 
                                 command=self.generate_menu, style='Accent.TButton')
        generate_btn.grid(row=0, column=2, padx=(10, 0))
        
        # 菜单预览区域
        preview_frame = ttk.LabelFrame(main_frame, text="生成的菜单", padding="10")
        preview_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 20))
        
        # 创建预览文本框
        self.preview_text = tk.Text(preview_frame, height=15, width=70, 
                                   font=('Arial', 10), wrap=tk.WORD)
        preview_scrollbar = ttk.Scrollbar(preview_frame, orient=tk.VERTICAL, 
                                         command=self.preview_text.yview)
        self.preview_text.configure(yscrollcommand=preview_scrollbar.set)
        
        self.preview_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        preview_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # 操作按钮区域
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=(0, 20))
        
        ttk.Button(button_frame, text="重新生成", 
                  command=self.regenerate_menu).grid(row=0, column=0, padx=(0, 10))
        ttk.Button(button_frame, text="导出Word", 
                  command=self.export_word).grid(row=0, column=1, padx=(0, 10))
        ttk.Button(button_frame, text="历史记录", 
                  command=self.show_history).grid(row=0, column=2, padx=(0, 10))
        ttk.Button(button_frame, text="清空预览", 
                  command=self.clear_preview).grid(row=0, column=3, padx=(0, 10))
        
        # 状态栏
        self.status_var = tk.StringVar()
        self.status_var.set("就绪 - 请输入目标金额")
        status_label = ttk.Label(main_frame, textvariable=self.status_var, 
                                relief=tk.SUNKEN, anchor=tk.W)
        status_label.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # 配置网格权重
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(0, weight=1)
        
        # 绑定回车键
        amount_entry.bind('<Return>', lambda e: self.generate_menu())
        
    def load_dishes_database(self):
        """加载菜品数据库"""
        try:
            # 检查是否存在示例数据文件
            data_file = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 
                                   'data', 'dishes.json')
            
            if os.path.exists(data_file):
                with open(data_file, 'r', encoding='utf-8') as f:
                    self.dishes_database = json.load(f)
                self.status_var.set(f"已加载 {len(self.dishes_database)} 道菜品")
            else:
                # 创建示例数据
                self.create_sample_dishes()
                self.status_var.set("已创建示例菜品数据")
                
        except Exception as e:
            messagebox.showerror("错误", f"加载菜品数据库失败：{str(e)}")
            self.status_var.set("加载菜品数据库失败")
    
    def create_sample_dishes(self):
        """创建示例菜品数据"""
        sample_dishes = [
            {"name": "宫保鸡丁", "price": 28.0, "category": "热菜"},
            {"name": "麻婆豆腐", "price": 18.0, "category": "热菜"},
            {"name": "水煮鱼", "price": 48.0, "category": "热菜"},
            {"name": "回锅肉", "price": 32.0, "category": "热菜"},
            {"name": "酸菜鱼", "price": 45.0, "category": "热菜"},
            {"name": "青椒肉丝", "price": 22.0, "category": "热菜"},
            {"name": "鱼香肉丝", "price": 26.0, "category": "热菜"},
            {"name": "糖醋里脊", "price": 35.0, "category": "热菜"},
            {"name": "红烧肉", "price": 38.0, "category": "热菜"},
            {"name": "白切鸡", "price": 42.0, "category": "热菜"},
            {"name": "蒜蓉青菜", "price": 12.0, "category": "素菜"},
            {"name": "干煸豆角", "price": 16.0, "category": "素菜"},
            {"name": "酸辣土豆丝", "price": 14.0, "category": "素菜"},
            {"name": "米饭", "price": 2.0, "category": "主食"},
            {"name": "馒头", "price": 1.5, "category": "主食"},
            {"name": "面条", "price": 8.0, "category": "主食"},
            {"name": "可乐", "price": 6.0, "category": "饮品"},
            {"name": "雪碧", "price": 6.0, "category": "饮品"},
            {"name": "啤酒", "price": 8.0, "category": "饮品"}
        ]
        
        # 保存到文件
        data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'data')
        os.makedirs(data_dir, exist_ok=True)
        
        with open(os.path.join(data_dir, 'dishes.json'), 'w', encoding='utf-8') as f:
            json.dump(sample_dishes, f, ensure_ascii=False, indent=2)
        
        self.dishes_database = sample_dishes
    
    def generate_menu(self):
        """生成菜单"""
        try:
            amount = self.target_amount.get()
            if amount <= 0:
                messagebox.showerror("错误", "请输入有效的金额")
                return
            
            # 直接使用实用算法
            from algorithm.realistic_menu_generator import RealisticMenuGenerator
            generator = RealisticMenuGenerator(self.dishes_database)
            self.generated_menu = generator.generate_menu(amount)
            
            # 显示预览
            self.show_preview()
            total_price = sum(item['price'] * item.get('quantity', 1) for item in self.generated_menu)
            dish_count = len(self.generated_menu)
            self.status_var.set(f"已生成菜单，共{dish_count}道菜，总价：{total_price:.2f}元")
            
            # 自动保存记录
            self.auto_save_record()
            
        except Exception as e:
            messagebox.showerror("错误", f"生成菜单失败：{str(e)}")
            self.status_var.set("生成菜单失败")
    
    def show_preview(self):
        """显示菜单预览"""
        if not self.generated_menu:
            return
        
        self.preview_text.delete(1.0, tk.END)
        
        # 生成预览文本
        preview_text = f"菜单预览\n"
        preview_text += f"{'='*50}\n"
        preview_text += f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        preview_text += f"目标金额：{self.target_amount.get():.2f}元\n"
        preview_text += f"实际总价：{sum(item['price'] * item.get('quantity', 1) for item in self.generated_menu):.2f}元\n"
        preview_text += f"{'='*50}\n\n"
        
        # 按简化分类显示菜品
        # 创建分类映射
        category_mapping = {
            '热烈推荐': '热菜', '精品小炒': '热菜', '特别推荐': '热菜',
            '营养蒸菜': '热菜', '锅仔系列': '热菜', '水煮系列': '热菜', '明档': '热菜',
            '蔬菜': '素菜', '精美凉菜': '凉菜', '汤羹系列': '汤', '主食点心': '主食',
            '白酒': '酒水', '红酒': '酒水', '老酒': '酒水', '啤酒': '酒水',
            '饮料': '饮料', '现榨热饮': '饮料', '加料/荤菜': '配菜'
        }
        
        simplified_categories = {}
        for item in self.generated_menu:
            original_cat = item['category']
            simple_cat = category_mapping.get(original_cat, original_cat)
            if simple_cat not in simplified_categories:
                simplified_categories[simple_cat] = []
            simplified_categories[simple_cat].append(item)
        
        # 按优先级显示
        display_order = ['热菜', '素菜', '凉菜', '汤', '主食', '配菜', '饮料', '酒水']
        
        for category in display_order:
            if category in simplified_categories:
                items = simplified_categories[category]
                preview_text += f"【{category}】\n"
                for item in items:
                    quantity = item.get('quantity', 1)
                    if quantity > 1:
                        preview_text += f"  {item['name']:<15} {item['price']:>6.2f}元 x{quantity} = {item['price']*quantity:.2f}元\n"
                    else:
                        preview_text += f"  {item['name']:<15} {item['price']:>8.2f}元\n"
                preview_text += "\n"
        
        self.preview_text.insert(1.0, preview_text)
    
    def regenerate_menu(self):
        """重新生成菜单"""
        if self.target_amount.get() > 0:
            self.generate_menu()
        else:
            messagebox.showwarning("警告", "请先输入目标金额")
    
    def export_word(self):
        """导出Word文档"""
        if not self.generated_menu:
            messagebox.showwarning("警告", "请先生成菜单")
            return
        
        try:
            from export.word_exporter import WordExporter
            exporter = WordExporter()
            
            # 选择保存路径
            filename = filedialog.asksaveasfilename(
                defaultextension=".docx",
                filetypes=[("Word文档", "*.docx"), ("所有文件", "*.*")],
                title="保存菜单文档"
            )
            
            if filename:
                exporter.export_menu(self.generated_menu, filename, self.target_amount.get())
                messagebox.showinfo("成功", f"菜单已导出到：{filename}")
                self.status_var.set("菜单导出成功")
            else:
                self.status_var.set("取消导出")
                
        except Exception as e:
            messagebox.showerror("错误", f"导出Word文档失败：{str(e)}")
            self.status_var.set("导出失败")
    
    def auto_save_record(self):
        """自动保存记录"""
        if not self.generated_menu:
            return
        
        try:
            record = {
                "timestamp": datetime.now().isoformat(),
                "target_amount": self.target_amount.get(),
                "actual_amount": sum(item['price'] * item.get('quantity', 1) for item in self.generated_menu),
                "menu_items": self.generated_menu
            }
            
            # 加载现有记录
            history_file = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 
                                      'data', 'history.json')
            
            history = []
            if os.path.exists(history_file):
                with open(history_file, 'r', encoding='utf-8') as f:
                    history = json.load(f)
            
            # 添加新记录
            history.append(record)
            
            # 只保留最近50条记录
            if len(history) > 50:
                history = history[-50:]
            
            # 保存记录
            os.makedirs(os.path.dirname(history_file), exist_ok=True)
            with open(history_file, 'w', encoding='utf-8') as f:
                json.dump(history, f, ensure_ascii=False, indent=2)
                
        except Exception as e:
            print(f"自动保存记录失败：{e}")
    
    def show_history(self):
        """显示历史记录"""
        try:
            history_file = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 
                                      'data', 'history.json')
            
            history = []
            if os.path.exists(history_file):
                with open(history_file, 'r', encoding='utf-8') as f:
                    history = json.load(f)
            
            # 创建历史记录窗口
            self.create_history_window(history)
            
        except Exception as e:
            messagebox.showerror("错误", f"加载历史记录失败：{str(e)}")
    
    def create_history_window(self, history):
        """创建历史记录窗口"""
        history_window = tk.Toplevel(self.root)
        history_window.title("历史记录")
        history_window.geometry("800x500")
        history_window.configure(bg='#f0f0f0')
        
        # 主框架
        main_frame = ttk.Frame(history_window, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 标题
        title_label = ttk.Label(main_frame, text="菜单生成历史记录", 
                               font=('微软雅黑', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # 创建Treeview显示历史记录
        columns = ('时间', '目标金额', '实际金额', '菜品数量')
        tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=15)
        
        # 定义列标题
        tree.heading('时间', text='生成时间')
        tree.heading('目标金额', text='目标金额(元)')
        tree.heading('实际金额', text='实际金额(元)')
        tree.heading('菜品数量', text='菜品数量')
        
        # 设置列宽
        tree.column('时间', width=150)
        tree.column('目标金额', width=100)
        tree.column('实际金额', width=100)
        tree.column('菜品数量', width=100)
        
        # 添加滚动条
        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        # 布局
        tree.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=1, column=1, sticky=(tk.N, tk.S))
        
        # 填充数据（最新的在前面）
        for i, record in enumerate(reversed(history)):
            timestamp = datetime.fromisoformat(record['timestamp']).strftime('%Y-%m-%d %H:%M')
            tree.insert('', 'end', values=(
                timestamp,
                f"{record['target_amount']:.2f}",
                f"{record['actual_amount']:.2f}",
                len(record['menu_items'])
            ))
        
        # 详情显示区域
        detail_frame = ttk.LabelFrame(main_frame, text="菜单详情", padding="10")
        detail_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        
        detail_text = tk.Text(detail_frame, height=8, width=70, font=('微软雅黑', 9))
        detail_scrollbar = ttk.Scrollbar(detail_frame, orient=tk.VERTICAL, command=detail_text.yview)
        detail_text.configure(yscrollcommand=detail_scrollbar.set)
        
        detail_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        detail_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # 绑定选择事件
        def on_select(event):
            selection = tree.selection()
            if selection:
                item = tree.item(selection[0])
                index = len(history) - 1 - tree.index(selection[0])  # 因为显示是倒序的
                record = history[index]
                
                # 显示菜单详情
                detail_text.delete(1.0, tk.END)
                detail_text.insert(1.0, self.format_menu_detail(record))
        
        tree.bind('<<TreeviewSelect>>', on_select)
        
        # 按钮区域
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=(10, 0))
        
        ttk.Button(button_frame, text="关闭", 
                  command=history_window.destroy).grid(row=0, column=0, padx=(0, 10))
        
        # 配置网格权重
        history_window.columnconfigure(0, weight=1)
        history_window.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        detail_frame.columnconfigure(0, weight=1)
        detail_frame.rowconfigure(0, weight=1)
    
    def format_menu_detail(self, record):
        """格式化菜单详情"""
        menu_items = record['menu_items']
        
        # 简化分类映射
        category_mapping = {
            '热烈推荐': '热菜', '精品小炒': '热菜', '特别推荐': '热菜',
            '营养蒸菜': '热菜', '锅仔系列': '热菜', '水煮系列': '热菜', '明档': '热菜',
            '蔬菜': '素菜', '精美凉菜': '凉菜', '汤羹系列': '汤', '主食点心': '主食',
            '白酒': '酒水', '红酒': '酒水', '老酒': '酒水', '啤酒': '酒水',
            '饮料': '饮料', '现榨热饮': '饮料', '加料/荤菜': '配菜'
        }
        
        # 按简化分类组织
        simplified_categories = {}
        for item in menu_items:
            original_cat = item['category']
            simple_cat = category_mapping.get(original_cat, original_cat)
            if simple_cat not in simplified_categories:
                simplified_categories[simple_cat] = []
            simplified_categories[simple_cat].append(item)
        
        # 生成详情文本
        detail_text = f"生成时间：{datetime.fromisoformat(record['timestamp']).strftime('%Y年%m月%d日 %H:%M:%S')}\n"
        detail_text += f"目标金额：{record['target_amount']:.2f}元\n"
        detail_text += f"实际总价：{record['actual_amount']:.2f}元\n"
        detail_text += f"{'='*50}\n\n"
        
        display_order = ['热菜', '素菜', '凉菜', '汤', '主食', '配菜', '饮料', '酒水']
        
        for category in display_order:
            if category in simplified_categories:
                items = simplified_categories[category]
                detail_text += f"【{category}】\n"
                for item in items:
                    quantity = item.get('quantity', 1)
                    if quantity > 1:
                        detail_text += f"  {item['name']} × {quantity}    {item['price'] * quantity:.2f}元\n"
                    else:
                        detail_text += f"  {item['name']}    {item['price']:.2f}元\n"
                detail_text += "\n"
        
        return detail_text
    
    def clear_preview(self):
        """清空预览"""
        self.preview_text.delete(1.0, tk.END)
        self.generated_menu = []
        self.status_var.set("预览已清空")
