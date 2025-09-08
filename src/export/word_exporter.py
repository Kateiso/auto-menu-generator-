#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Word文档导出模块
将生成的菜单导出为Word文档
"""

from datetime import datetime
from typing import List, Dict
import os

try:
    from docx import Document
    from docx.shared import Inches, Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_ALIGN_VERTICAL
    from docx.oxml.shared import OxmlElement, qn
except ImportError:
    # 如果没有安装python-docx，创建一个模拟类
    class Document:
        def __init__(self):
            pass
        def add_heading(self, *args, **kwargs):
            pass
        def add_paragraph(self, *args, **kwargs):
            pass
        def save(self, *args, **kwargs):
            pass
    
    class WD_ALIGN_PARAGRAPH:
        CENTER = 1
        RIGHT = 2
    
    class WD_ALIGN_VERTICAL:
        TOP = 0
    
    class Pt:
        def __init__(self, val):
            pass
    
    class Inches:
        def __init__(self, val):
            pass

class WordExporter:
    def __init__(self):
        self.template_path = self._get_template_path()
        
    def _get_template_path(self) -> str:
        """获取模板文件路径"""
        # 检查是否存在自定义模板
        custom_template = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 
                                     'templates', 'menu_template.docx')
        
        if os.path.exists(custom_template):
            return custom_template
        return None
    
    def export_menu(self, menu_items: List[Dict], output_path: str, target_amount: float):
        """
        导出菜单为Word文档
        
        Args:
            menu_items: 菜单菜品列表
            output_path: 输出文件路径
            target_amount: 目标金额
        """
        try:
            # 创建文档
            if self.template_path and os.path.exists(self.template_path):
                doc = Document(self.template_path)
            else:
                doc = Document()
                self._apply_default_styling(doc)
            
            # 添加标题
            self._add_title(doc)
            
            # 添加基本信息
            self._add_basic_info(doc, target_amount, menu_items)
            
            # 添加菜单内容
            self._add_menu_content(doc, menu_items)
            
            # 添加盖章处
            self._add_stamp_area(doc)
            
            # 保存文档
            doc.save(output_path)
            
        except Exception as e:
            raise Exception(f"导出Word文档失败：{str(e)}")
    
    def _apply_default_styling(self, doc: Document):
        """应用默认样式（优化版适合一页显示）"""
        # 设置页面边距 - 减少边距以节省空间
        sections = doc.sections
        for section in sections:
            section.top_margin = Inches(0.7)
            section.bottom_margin = Inches(0.7)
            section.left_margin = Inches(0.8)
            section.right_margin = Inches(0.8)
            
        # 设置默认字体和行距
        style = doc.styles['Normal']
        style.font.name = '微软雅黑'
        style.font.size = Pt(10)
        style.paragraph_format.space_after = Pt(2)  # 减少段落间距
    
    def _add_title(self, doc: Document):
        """添加标题（简化版）"""
        title = doc.add_heading('餐饮消费清单', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        title.runs[0].font.size = Pt(16)  # 适中的标题大小
        title.runs[0].font.name = '微软雅黑'
    
    def _add_basic_info(self, doc: Document, target_amount: float, menu_items: List[Dict]):
        """添加基本信息（简化版用于报销）"""
        # 只显示必要的信息 - 用于报销
        actual_amount = sum(item['price'] * item.get('quantity', 1) for item in menu_items)
        
        # 简洁的总价信息，不显示技术细节
        total_info = doc.add_paragraph(f'合计：{actual_amount:.2f}元')
        total_info.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        total_info.runs[0].font.size = Pt(12)
        total_info.runs[0].font.bold = True
        total_info.runs[0].font.name = '微软雅黑'
        
        # 添加简洁分隔线
        doc.add_paragraph('─' * 30)
    
    def _add_menu_content(self, doc: Document, menu_items: List[Dict]):
        """添加菜单内容（智能一页适配）"""
        # 简化分类映射
        category_mapping = {
            '热烈推荐': '热菜', '精品小炒': '热菜', '特别推荐': '热菜',
            '营养蒸菜': '热菜', '锅仔系列': '热菜', '水煮系列': '热菜', '明档': '热菜',
            '蔬菜': '素菜', '精美凉菜': '凉菜', '汤羹系列': '汤', '主食点心': '主食',
            '白酒': '酒水', '红酒': '酒水', '老酒': '酒水', '啤酒': '酒水',
            '饮料': '饮料', '现榨热饮': '饮料', '加料/荤菜': '配菜'
        }
        
        # 按简化分类组织菜品
        simplified_categories = {}
        for item in menu_items:
            original_cat = item['category']
            simple_cat = category_mapping.get(original_cat, original_cat)
            if simple_cat not in simplified_categories:
                simplified_categories[simple_cat] = []
            simplified_categories[simple_cat].append(item)
        
        # 显示顺序
        display_order = ['热菜', '素菜', '凉菜', '汤', '主食', '配菜', '饮料', '酒水']
        
        # 根据菜品数量智能调整格式
        total_items = len(menu_items)
        print(f"📄 菜品总数: {total_items}道，选择适配格式...")
        
        if total_items <= 15:
            self._format_normal(doc, simplified_categories, display_order)
        elif total_items <= 25:
            self._format_compact(doc, simplified_categories, display_order)
        else:
            # 超过25道菜都用双栏格式，保持清晰
            self._format_two_column(doc, simplified_categories, display_order)
    
    def _format_normal(self, doc: Document, categories: dict, display_order: list):
        """正常格式 (≤15道菜)"""
        for category in display_order:
            if category in categories:
                items = categories[category]
                
                # 分类标题
                category_para = doc.add_paragraph()
                category_run = category_para.add_run(f'【{category}】')
                category_run.font.size = Pt(11)
                category_run.font.bold = True
                category_run.font.name = '微软雅黑'
                
                # 菜品列表
                for item in items:
                    dish_para = doc.add_paragraph()
                    dish_para.paragraph_format.space_after = Pt(3)
                    
                    quantity = item.get('quantity', 1)
                    if quantity > 1:
                        dish_text = f"{item['name']} × {quantity}"
                        price_text = f"{item['price'] * quantity:.2f}元"
                    else:
                        dish_text = item['name']
                        price_text = f"{item['price']:.2f}元"
                    
                    dish_run = dish_para.add_run(dish_text)
                    dish_run.font.size = Pt(10)
                    dish_run.font.name = '微软雅黑'
                    
                    price_run = dish_para.add_run(f"\t{price_text}")
                    price_run.font.size = Pt(10)
                    price_run.font.name = '微软雅黑'
                    
                    tab_stops = dish_para.paragraph_format.tab_stops
                    tab_stops.add_tab_stop(Inches(4.5))
    
    def _format_compact(self, doc: Document, categories: dict, display_order: list):
        """紧凑格式 (16-25道菜)"""
        print("使用紧凑格式")
        for category in display_order:
            if category in categories:
                items = categories[category]
                
                # 分类标题 - 更小
                category_para = doc.add_paragraph()
                category_para.paragraph_format.space_after = Pt(1)
                category_run = category_para.add_run(f'【{category}】')
                category_run.font.size = Pt(10)
                category_run.font.bold = True
                category_run.font.name = '微软雅黑'
                
                # 菜品列表 - 紧凑
                for item in items:
                    dish_para = doc.add_paragraph()
                    dish_para.paragraph_format.space_after = Pt(0)  # 无间距
                    
                    quantity = item.get('quantity', 1)
                    if quantity > 1:
                        dish_text = f"{item['name']} × {quantity}"
                        price_text = f"{item['price'] * quantity:.2f}元"
                    else:
                        dish_text = item['name']
                        price_text = f"{item['price']:.2f}元"
                    
                    dish_run = dish_para.add_run(dish_text)
                    dish_run.font.size = Pt(9)
                    dish_run.font.name = '微软雅黑'
                    
                    price_run = dish_para.add_run(f"\t{price_text}")
                    price_run.font.size = Pt(9)
                    price_run.font.name = '微软雅黑'
                    
                    tab_stops = dish_para.paragraph_format.tab_stops
                    tab_stops.add_tab_stop(Inches(4.0))
    
    def _format_two_column(self, doc: Document, categories: dict, display_order: list):
        """双栏格式 (>25道菜)"""
        print("使用双栏格式")
        
        # 将所有菜品收集到一个列表
        all_items = []
        for category in display_order:
            if category in categories:
                all_items.append(('category', category))
                for item in categories[category]:
                    all_items.append(('item', item))
        
        # 计算每栏的项目数
        mid_point = len(all_items) // 2
        left_items = all_items[:mid_point]
        right_items = all_items[mid_point:]
        
        # 创建表格实现双栏
        table = doc.add_table(rows=max(len(left_items), len(right_items)), cols=2)
        try:
            table.style = 'Table Grid'
        except:
            pass  # 如果没有安装python-docx，忽略样式设置
        
        # 设置列宽
        for column in table.columns:
            column.width = Inches(2.2)
        
        # 填充左栏
        for i, (item_type, content) in enumerate(left_items):
            cell = table.cell(i, 0)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            para = cell.paragraphs[0]
            
            if item_type == 'category':
                run = para.add_run(f'【{content}】')
                run.font.size = Pt(9)
                run.font.bold = True
                run.font.name = '微软雅黑'
            else:
                quantity = content.get('quantity', 1)
                if quantity > 1:
                    text = f"{content['name']} × {quantity} - {content['price'] * quantity:.2f}元"
                else:
                    text = f"{content['name']} - {content['price']:.2f}元"
                run = para.add_run(text)
                run.font.size = Pt(8)
                run.font.name = '微软雅黑'
            
            para.paragraph_format.space_after = Pt(0)
        
        # 填充右栏
        for i, (item_type, content) in enumerate(right_items):
            if i < len(table.rows):
                cell = table.cell(i, 1)
                cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
                para = cell.paragraphs[0]
                
                if item_type == 'category':
                    run = para.add_run(f'【{content}】')
                    run.font.size = Pt(9)
                    run.font.bold = True
                    run.font.name = '微软雅黑'
                else:
                    quantity = content.get('quantity', 1)
                    if quantity > 1:
                        text = f"{content['name']} × {quantity} - {content['price'] * quantity:.2f}元"
                    else:
                        text = f"{content['name']} - {content['price']:.2f}元"
                    run = para.add_run(text)
                    run.font.size = Pt(8)
                    run.font.name = '微软雅黑'
                
                para.paragraph_format.space_after = Pt(0)
    
    
    def _add_stamp_area(self, doc: Document):
        """添加盖章处（简化版）"""
        # 添加一些空间
        doc.add_paragraph()
        
        # 简洁的签名区域
        signature_area = doc.add_paragraph()
        signature_area.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        signature_run = signature_area.add_run("经办人：________________")
        signature_run.font.size = Pt(10)
        signature_run.font.name = '微软雅黑'
        
        # 日期区域
        date_area = doc.add_paragraph()
        date_area.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        date_run = date_area.add_run(f"日期：{datetime.now().strftime('%Y年%m月%d日')}")
        date_run.font.size = Pt(10)
        date_run.font.name = '微软雅黑'
    
    def create_template(self, template_path: str):
        """创建模板文件"""
        try:
            doc = Document()
            
            # 应用默认样式
            self._apply_default_styling(doc)
            
            # 添加模板内容
            self._add_title(doc)
            self._add_basic_info(doc, 1000.0, [])  # 示例数据
            self._add_menu_content(doc, [])  # 空菜单
            self._add_stamp_area(doc)
            
            # 保存模板
            doc.save(template_path)
            
        except Exception as e:
            raise Exception(f"创建模板失败：{str(e)}")
    
    def export_simple_text(self, menu_items: List[Dict], output_path: str, target_amount: float):
        """
        导出为简单文本文件（备用方案，报销格式）
        """
        try:
            # 简化分类映射
            category_mapping = {
                '热烈推荐': '热菜', '精品小炒': '热菜', '特别推荐': '热菜',
                '营养蒸菜': '热菜', '锅仔系列': '热菜', '水煮系列': '热菜', '明档': '热菜',
                '蔬菜': '素菜', '精美凉菜': '凉菜', '汤羹系列': '汤', '主食点心': '主食',
                '白酒': '酒水', '红酒': '酒水', '老酒': '酒水', '啤酒': '酒水',
                '饮料': '饮料', '现榨热饮': '饮料', '加料/荤菜': '配菜'
            }
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write("餐饮消费清单\n")
                f.write("─" * 30 + "\n\n")
                
                # 按简化分类显示菜品
                simplified_categories = {}
                for item in menu_items:
                    original_cat = item['category']
                    simple_cat = category_mapping.get(original_cat, original_cat)
                    if simple_cat not in simplified_categories:
                        simplified_categories[simple_cat] = []
                    simplified_categories[simple_cat].append(item)
                
                display_order = ['热菜', '素菜', '凉菜', '汤', '主食', '配菜', '饮料', '酒水']
                
                for category in display_order:
                    if category in simplified_categories:
                        items = simplified_categories[category]
                        f.write(f"【{category}】\n")
                        for item in items:
                            quantity = item.get('quantity', 1)
                            if quantity > 1:
                                f.write(f"  {item['name']} × {quantity}    {item['price'] * quantity:.2f}元\n")
                            else:
                                f.write(f"  {item['name']}    {item['price']:.2f}元\n")
                        f.write("\n")
                
                # 总计
                actual_amount = sum(item['price'] * item.get('quantity', 1) for item in menu_items)
                f.write("─" * 30 + "\n")
                f.write(f"合计：{actual_amount:.2f}元\n\n")
                
                # 简洁的签名区域
                f.write(f"经办人：________________\n")
                f.write(f"日期：{datetime.now().strftime('%Y年%m月%d日')}\n")
                
        except Exception as e:
            raise Exception(f"导出文本文件失败：{str(e)}")
