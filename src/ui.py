# UI 显示和交互

import pygame
from typing import Tuple, List
from constants import *


class Button:
    """按钮类"""
    
    def __init__(self, x: int, y: int, width: int, height: int, text: str, color: Tuple[int, int, int]):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover = False
    
    def draw(self, screen: pygame.Surface, font: pygame.font.Font) -> None:
        """绘制按钮"""
        # 绘制按钮背景
        color = tuple(min(c + 30, 255) for c in self.color) if self.hover else self.color
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, COLOR_BLACK, self.rect, 2)
        
        # 绘制文字
        text_surface = font.render(self.text, True, COLOR_BLACK)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
    
    def is_clicked(self, pos: Tuple[int, int]) -> bool:
        """检查是否被点击"""
        return self.rect.collidepoint(pos)
    
    def update(self, pos: Tuple[int, int]) -> None:
        """更新悬停状态"""
        self.hover = self.rect.collidepoint(pos)


class GameUI:
    """游戏UI管理"""
    
    def __init__(self):
        self.font_title = pygame.font.Font(FONT_PATH, FONT_SIZE_TITLE)
        self.font_large = pygame.font.Font(FONT_PATH, FONT_SIZE_LARGE)
        self.font_normal = pygame.font.Font(FONT_PATH, FONT_SIZE_NORMAL)
        self.font_small = pygame.font.Font(FONT_PATH, FONT_SIZE_SMALL)
        
        self.message = ""
        self.message_timer = 0
    
    def draw_prompt(self, screen: pygame.Surface) -> None:
        """绘制提示文字"""
        prompt = self.font_normal.render("请判断这组数字是否有解：", True, COLOR_BLACK)
        screen.blit(prompt, (50, 310))

    def draw_title(self, screen: pygame.Surface) -> None:
        """绘制标题"""
        title = self.font_title.render("24 Game", True, COLOR_BLUE)
        screen.blit(title, (WINDOW_WIDTH // 2 - title.get_width() // 2, 20))
    
    def draw_numbers(self, screen: pygame.Surface, numbers: List[int]) -> None:
        """绘制数字"""
        label = self.font_normal.render("数字:", True, COLOR_BLACK)
        screen.blit(label, (50, 100))
        
        x_start = 200
        for i, num in enumerate(numbers):
            # 绘制数字框
            pygame.draw.rect(screen, COLOR_YELLOW, (x_start + i * 120, 90, 100, 60))
            pygame.draw.rect(screen, COLOR_BLACK, (x_start + i * 120, 90, 100, 60), 2)
            
            # 绘制数字
            num_text = self.font_large.render(str(num), True, COLOR_BLACK)
            screen.blit(num_text, (x_start + i * 120 + 35, 105))
    
    def draw_target(self, screen: pygame.Surface, target: int) -> None:
        """绘制目标"""
        label = self.font_normal.render(f"目标: {target}", True, COLOR_RED)
        screen.blit(label, (50, 180))
    
    def draw_score(self, screen: pygame.Surface, score: int) -> None:
        """绘制分数"""
        score_text = self.font_normal.render(f"分数: {score}", True, COLOR_GREEN)
        screen.blit(score_text, (50, 230))
    
    def draw_time(self, screen: pygame.Surface, time_remaining: float) -> None:
        """绘制剩余时间"""
        minutes = int(time_remaining) // 60
        seconds = int(time_remaining) % 60
        time_text = self.font_normal.render(f"时间: {minutes}:{seconds:02d}", True, COLOR_BLACK)
        screen.blit(time_text, (WINDOW_WIDTH - 250, 50))
    
    def draw_message(self, screen: pygame.Surface) -> None:
        """绘制提示信息"""
        if self.message_timer > 0:
            message_surface = self.font_normal.render(self.message, True, COLOR_GREEN)
            screen.blit(message_surface, (WINDOW_WIDTH // 2 - message_surface.get_width() // 2, 450))
            self.message_timer -= 1
    
    def show_message(self, message: str, duration: int = 120) -> None:
        """显示临时消息"""
        self.message = message
        self.message_timer = duration
    

