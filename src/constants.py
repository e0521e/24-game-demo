# 游戏常量配置

import os
import sys


def _get_chinese_font() -> str:
    """获取系统支持中文的字体路径"""
    if sys.platform == "win32":
        candidates = [
            "C:/Windows/Fonts/msyh.ttc",
            "C:/Windows/Fonts/simhei.ttf",
            "C:/Windows/Fonts/simsun.ttc",
        ]
        for path in candidates:
            if os.path.exists(path):
                return path
    return None


FONT_PATH = _get_chinese_font()

# 窗口设置
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FPS = 60
WINDOW_TITLE = "24 Game - 简化版"

# 颜色定义
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_GRAY = (128, 128, 128)
COLOR_LIGHT_GRAY = (200, 200, 200)
COLOR_BLUE = (0, 102, 204)
COLOR_GREEN = (34, 139, 34)
COLOR_RED = (220, 20, 60)
COLOR_YELLOW = (255, 215, 0)

# 字体大小
FONT_SIZE_TITLE = 48
FONT_SIZE_LARGE = 32
FONT_SIZE_NORMAL = 24
FONT_SIZE_SMALL = 18

# 游戏设置
GAME_TIME_LIMIT = 180  # 秒数，3分钟
TARGET_NUMBER = 24
NUMBER_COUNT = 4
MIN_NUMBER = 1
MAX_NUMBER = 9

# 按钮设置
BUTTON_WIDTH = 100
BUTTON_HEIGHT = 50
BUTTON_MARGIN = 10
