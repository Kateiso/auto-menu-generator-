# 🍽️ 自动菜单生成器 | Auto Menu Generator

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Windows%20%7C%20Linux-lightgrey.svg)]()

> 🚀 A smart tool that quickly generates restaurant menus based on target amounts, specifically designed for invoice meal planning needs.

[中文文档](./使用说明.md) | [English](#english-version)

## 🎯 核心特点 | Key Features

- **⚡ 快速生成**：输入金额，30秒内智能生成菜单
- **🧠 智能算法**：AI凑菜算法，考虑搭配合理性和价格匹配
- **📄 专业导出**：生成排版整洁的Word文档，便于打印盖章
- **🖥️ 简洁界面**：操作简单，任何人都能轻松使用
- **🔒 本地部署**：数据安全，无需联网，保护隐私

## 🚀 快速开始 | Quick Start

### 环境要求 | Requirements
- Python 3.7+
- macOS/Windows/Linux

### 安装 | Installation
```bash
# Clone the repository
git clone https://github.com/Kateiso/自动菜单生成器.git
cd 自动菜单生成器

# Install dependencies
pip install -r requirements.txt

# Run the application
python run.py
```

### macOS 快速启动
```bash
# 直接双击启动文件
./启动菜单器.command
```

## 📱 使用说明 | Usage

### 1. 输入目标金额
在"输入目标金额"区域输入需要凑菜的目标金额

### 2. 智能生成菜单
点击"生成菜单"按钮，系统自动：
- 从500+菜品数据库中智能选择
- 确保总价与目标金额匹配（误差≤5元）
- 考虑菜品搭配合理性和分类多样性
- 避免重复菜品，确保菜单丰富

### 3. 预览和调整
- 实时预览生成的菜单
- 支持"重新生成"获得不同组合
- 可清空重新开始

### 4. 导出和保存
- **Word导出**：生成专业Word文档
- **历史记录**：保存菜单便于查询复用

## 🏗️ 项目结构 | Project Structure

```
自动菜单生成器/
├── src/                    # 源代码 | Source code
│   ├── main.py            # 主程序入口 | Main entry
│   ├── gui/               # GUI界面模块 | GUI module
│   ├── algorithm/         # 智能算法模块 | Algorithm module
│   └── export/            # 导出模块 | Export module
├── data/                  # 数据文件 | Data files
│   ├── dishes.json        # 菜品数据库 | Dishes database
│   └── history.json       # 历史记录 | History records
├── docs/                  # 文档 | Documentation
├── requirements.txt       # 依赖列表 | Dependencies
├── LICENSE               # 许可证 | License
└── README.md             # 项目说明 | Project description
```

## 🔧 技术架构 | Technical Architecture

### 核心技术栈 | Tech Stack
- **GUI**: Python + tkinter（跨平台原生界面）
- **算法**: 智能凑菜算法，多策略生成
- **文档生成**: python-docx（Word文档）
- **数据存储**: JSON本地存储

### 算法特点 | Algorithm Features
- **多策略生成**：平衡、分类、价格优化策略
- **智能评估**：综合价格匹配度、数量、分类多样性
- **自动优化**：支持菜单优化和菜品替换
- **容错处理**：确保总能生成合理菜单

## 📊 性能指标 | Performance

- **生成速度**: ≤ 30秒
- **金额精度**: 误差 ≤ 5元
- **菜品范围**: 10-20道菜品
- **分类覆盖**: 热菜、素菜、主食、饮品等

## 🤝 贡献指南 | Contributing

欢迎提交 Issue 和 Pull Request！

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

## 📄 许可证 | License

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 📞 联系方式 | Contact

- 项目维护者: Kateiso
- 问题反馈: [GitHub Issues](https://github.com/Kateiso/自动菜单生成器/issues)

---

## English Version

### 🎯 About

Auto Menu Generator is an intelligent tool designed to quickly generate restaurant menus based on target amounts. Perfect for restaurant invoice meal planning scenarios.

### ✨ Features

- **Fast Generation**: Generate menus within 30 seconds
- **Smart Algorithm**: AI-powered dish selection with reasonable pairing
- **Professional Export**: Generate well-formatted Word documents
- **Simple Interface**: Easy to use for everyone
- **Local Deployment**: Secure and private, no internet required

### 🚀 Quick Start

```bash
git clone https://github.com/Kateiso/自动菜单生成器.git
cd 自动菜单生成器
pip install -r requirements.txt
python run.py
```

### 🔧 Tech Stack

- **Frontend**: Python + tkinter
- **Algorithm**: Smart menu generation with multiple strategies
- **Export**: python-docx for Word document generation
- **Storage**: Local JSON file storage

---

**让菜单生成更智能！| Making menu generation smarter!** 🍽️✨
