# 24 Game 简化版 - 项目说明

## 项目概述

这是一个基于Python的2D游戏项目，实现24 Game的简化版本。玩家需要使用四个数字和基本的数学运算（+、-、*、÷）来得到目标数字24。

## 项目结构
```
24-game-demo/
├── src/
│   ├── main.py           # 游戏主程序入口
│   ├── game_logic.py     # 游戏核心逻辑
│   ├── ui.py             # UI显示和交互
│   └── constants.py      # 配置常量
├── assets/               # 游戏资源（字体、图片等）
├── requirements.txt      # Python依赖
└── README.md            # 项目说明
```

## 开发指南

- **语言**: Python 3.8+
- **框架**: pygame
- **主要特性**: 
  - 随机生成4个1-9的数字
  - 支持+、-、*、÷四种运算
  - 计时和评分系统
  - 简洁的图形界面

## 如何运行

1. 安装依赖: `pip install -r requirements.txt`
2. 启动游戏: `python src/main.py`
