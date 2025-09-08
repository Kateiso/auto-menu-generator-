#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
实用菜单生成算法
基于真实用餐场景的搭配规则
"""

import random
from typing import List, Dict, Tuple
from collections import defaultdict

class RealisticMenuGenerator:
    def __init__(self, dishes_database: List[Dict]):
        self.dishes = dishes_database
        self.categories = self._extract_categories()
        self.simplified_categories = self._create_simplified_mapping()
        self.dishes_by_simple_category = self._reorganize_dishes()
        
    def _extract_categories(self) -> Dict[str, List[Dict]]:
        """提取原始菜品分类"""
        categories = defaultdict(list)
        for dish in self.dishes:
            categories[dish['category']].append(dish)
        return dict(categories)
    
    def _create_simplified_mapping(self) -> Dict[str, str]:
        """创建简化分类映射"""
        return {
            # 热菜 - 主要菜品
            '热烈推荐': '热菜',
            '精品小炒': '热菜', 
            '特别推荐': '热菜',
            '营养蒸菜': '热菜',
            '锅仔系列': '热菜',
            '水煮系列': '热菜',
            '明档': '热菜',
            
            # 素菜
            '蔬菜': '素菜',
            
            # 凉菜
            '精美凉菜': '凉菜',
            
            # 汤
            '汤羹系列': '汤',
            
            # 主食
            '主食点心': '主食',
            
            # 酒水
            '白酒': '酒水',
            '红酒': '酒水', 
            '老酒': '酒水',
            '啤酒': '酒水',
            
            # 饮料
            '饮料': '饮料',
            '现榨热饮': '饮料',
            
            # 配菜
            '加料/荤菜': '配菜'
        }
    
    def _reorganize_dishes(self) -> Dict[str, List[Dict]]:
        """重新组织菜品按简化分类"""
        simplified = defaultdict(list)
        
        # 需要特殊处理的物品
        per_person_items = ['餐位', '湿巾', '餐具', '纸巾', '茶位']
        excluded_items = ['加工费', '服务费']
        
        for dish in self.dishes:
            # 跳过不合理的物品
            if any(item in dish['name'] for item in excluded_items):
                continue
                
            # 特殊标记按人数计算的物品
            if any(item in dish['name'] for item in per_person_items):
                dish['per_person'] = True
                simplified['配菜'].append(dish)
                continue
            else:
                dish['per_person'] = False
            
            # 按简化分类归类
            original_category = dish['category']
            simple_category = self.simplified_categories.get(original_category, '其他')
            
            # 进一步筛选饮料分类中的异常项
            if simple_category == '饮料':
                if any(bad in dish['name'] for bad in ['加工费', '费']):
                    continue
                    
            simplified[simple_category].append(dish)
        
        return dict(simplified)
    
    def _estimate_people_count(self, target_amount: float) -> int:
        """根据金额估算用餐人数"""
        if target_amount <= 150:
            return 2  # 1-2人
        elif target_amount <= 300:
            return 3  # 2-3人
        elif target_amount <= 500:
            return 4  # 3-4人
        elif target_amount <= 800:
            return 6  # 4-6人
        elif target_amount <= 1200:
            return 8  # 6-8人
        else:
            return max(8, int(target_amount / 150))  # 按人均150估算
    
    def _calculate_category_targets(self, people_count: int, target_amount: float) -> Dict[str, Tuple[int, int]]:
        """计算各分类的目标数量"""
        # 基础搭配规则
        base_rules = {
            '热菜': (max(2, people_count), max(4, people_count * 2)),    # 热菜是主力
            '素菜': (1, max(2, people_count // 2 + 1)),                 # 适量素菜
            '凉菜': (0, max(1, people_count // 3)),                     # 凉菜不要太多
            '汤': (0, 1),                                               # 最多一道汤
            '主食': (1, max(1, people_count // 4 + 1)),                 # 少量主食
            '酒水': (0, max(1, people_count // 4)),                     # 可选酒水
            '饮料': (0, max(1, people_count // 4)),                     # 少量饮料
            '配菜': (0, people_count if people_count <= 6 else 0),      # 餐具等按人数
        }
        
        # 根据金额调整
        if target_amount >= 800:  # 大餐可以丰富一些
            base_rules['凉菜'] = (1, 2)
            base_rules['汤'] = (1, 1)
            base_rules['酒水'] = (0, 2)
        
        return base_rules
    
    def generate_menu(self, target_amount: float, tolerance: float = 5.0) -> List[Dict]:
        """生成实用菜单"""
        people_count = self._estimate_people_count(target_amount)
        category_targets = self._calculate_category_targets(people_count, target_amount)
        
        print(f"🍽️ 估算用餐人数: {people_count}人")
        
        menu = []
        remaining_amount = target_amount
        
        # 按优先级生成菜品
        priority_order = ['热菜', '素菜', '主食', '汤', '凉菜', '配菜', '饮料', '酒水']
        
        for category in priority_order:
            if category not in self.dishes_by_simple_category:
                continue
                
            min_count, max_count = category_targets.get(category, (0, 0))
            dishes_in_category = self.dishes_by_simple_category[category]
            
            if not dishes_in_category:
                continue
            
            # 添加该分类的菜品
            added_count = self._add_dishes_from_simplified_category(
                menu, dishes_in_category, min_count, max_count, 
                remaining_amount, tolerance, people_count
            )
            
            remaining_amount = target_amount - sum(item['price'] * item.get('quantity', 1) for item in menu)
            
            print(f"  {category}: 添加了{added_count}道，剩余金额: {remaining_amount:.2f}")
        
        # 如果还有剩余金额，优先补充热菜
        attempts = 0
        while remaining_amount > tolerance and attempts < 20:
            if '热菜' in self.dishes_by_simple_category:
                suitable_dishes = [
                    d for d in self.dishes_by_simple_category['热菜']
                    if d['price'] <= remaining_amount + tolerance and
                       not any(existing['name'] == d['name'] for existing in menu)
                ]
                
                if suitable_dishes:
                    dish = random.choice(suitable_dishes)
                    dish_copy = dish.copy()
                    dish_copy['quantity'] = 1
                    menu.append(dish_copy)
                    remaining_amount -= dish['price']
                    print(f"  补充热菜: {dish['name']}")
                else:
                    break
            else:
                break
            attempts += 1
        
        return menu
    
    def _add_dishes_from_simplified_category(self, menu: List[Dict], dishes: List[Dict], 
                                           min_count: int, max_count: int, 
                                           remaining_amount: float, tolerance: float,
                                           people_count: int) -> int:
        """从简化分类中添加菜品"""
        added_count = 0
        
        # 先满足最小需求
        for _ in range(min_count):
            if remaining_amount <= tolerance:
                break
                
            suitable_dishes = [
                d for d in dishes 
                if d['price'] <= remaining_amount + tolerance and
                   not any(existing['name'] == d['name'] for existing in menu)
            ]
            
            if not suitable_dishes:
                break
            
            dish = random.choice(suitable_dishes)
            dish_copy = dish.copy()
            
            # 处理按人数计算的物品
            if dish.get('per_person', False):
                quantity = people_count
                total_price = dish['price'] * quantity
                if total_price <= remaining_amount + tolerance:
                    dish_copy['quantity'] = quantity
                    menu.append(dish_copy)
                    remaining_amount -= total_price
                    added_count += 1
            else:
                dish_copy['quantity'] = 1
                menu.append(dish_copy)
                remaining_amount -= dish['price']
                added_count += 1
        
        # 然后在允许范围内继续添加
        while added_count < max_count and remaining_amount > tolerance:
            suitable_dishes = [
                d for d in dishes 
                if d['price'] <= remaining_amount + tolerance and
                   not any(existing['name'] == d['name'] for existing in menu)
            ]
            
            if not suitable_dishes:
                break
            
            dish = random.choice(suitable_dishes)
            dish_copy = dish.copy()
            dish_copy['quantity'] = 1
            menu.append(dish_copy)
            remaining_amount -= dish['price']
            added_count += 1
        
        return added_count
    
    def _evaluate_menu(self, menu: List[Dict], target_amount: float) -> float:
        """评估菜单质量"""
        if not menu:
            return float('inf')
        
        actual_amount = sum(item['price'] * item.get('quantity', 1) for item in menu)
        
        # 价格匹配度
        price_score = abs(actual_amount - target_amount)
        
        # 分类合理性
        category_counts = defaultdict(int)
        for item in menu:
            # 找到简化分类
            original_cat = item['category']
            simple_cat = self.simplified_categories.get(original_cat, '其他')
            category_counts[simple_cat] += 1
        
        # 检查关键分类
        category_score = 0
        if category_counts['热菜'] < 2:
            category_score += 50  # 热菜太少重罚
        if category_counts['素菜'] == 0 and len(menu) > 5:
            category_score += 20  # 没有素菜
        if category_counts['凉菜'] > 2:
            category_score += 30  # 凉菜太多
        if category_counts['饮料'] > 1:
            category_score += 20  # 饮料太多
        
        return price_score + category_score
