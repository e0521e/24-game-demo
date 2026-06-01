#!/usr/bin/env python3
# 24 Game 简化版 - 主程序

import pygame
import sys

from constants import *
from game_logic import GameLogic
from ui import GameUI, Button


class Game:
    """游戏主类"""
    
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption(WINDOW_TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        
        # 游戏组件
        self.game_logic = GameLogic()
        self.ui = GameUI()
        
        # 按钮 - 选择有解/无解
        self.has_sol_button = Button(
            x=250, y=380, width=120, height=50,
            text="有解", color=COLOR_BLUE
        )
        self.no_sol_button = Button(
            x=430, y=380, width=120, height=50,
            text="无解", color=COLOR_RED
        )
        self.new_game_button = Button(
            x=WINDOW_WIDTH // 2 - 50, y=520,
            width=100, height=50,
            text="新游戏", color=COLOR_GREEN
        )

        # 游戏状态
        self.game_started = False
        self.game_over = False
        self.font_small = pygame.font.Font(FONT_PATH, FONT_SIZE_SMALL)

        self.start_new_game()
    
    def start_new_game(self) -> None:
        """开始新游戏"""
        self.game_logic.reset_game()
        self.game_started = True
        self.game_over = False
        self.ui.show_message("新游戏开始！", 120)
    
    def handle_events(self) -> None:
        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.MOUSEMOTION:
                mouse_pos = event.pos
                self.has_sol_button.update(mouse_pos)
                self.no_sol_button.update(mouse_pos)
                self.new_game_button.update(mouse_pos)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if not self.game_over:
                    if self.has_sol_button.is_clicked(mouse_pos):
                        self.handle_guess(True)
                    elif self.no_sol_button.is_clicked(mouse_pos):
                        self.handle_guess(False)
                if self.new_game_button.is_clicked(mouse_pos):
                    self.start_new_game()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
    
    def handle_guess(self, user_says_has_solution: bool) -> None:
        """处理用户的有解/无解判断"""
        correct = self.game_logic.check_answer(user_says_has_solution)
        actual = self.game_logic.has_solution

        if correct:
            self.ui.show_message("正确！获得 100 分！", 150)
            self.game_logic.add_score(100)
            self.game_logic.generate_numbers()
        else:
            hint = "有解" if actual else "无解"
            self.ui.show_message(f"错误！该组数字{hint}，进入下一题", 150)
            self.game_logic.generate_numbers()
    
    def update(self) -> None:
        """更新游戏状态"""
        if self.game_started and not self.game_over:
            delta_time = self.clock.tick(FPS) / 1000.0
            self.game_logic.update_time(delta_time)
            
            if self.game_logic.is_time_up():
                self.game_over = True
                self.ui.show_message(
                    f"游戏结束！最终分数: {self.game_logic.score}", 
                    FPS * 3
                )
        else:
            self.clock.tick(FPS)
    
    def draw(self) -> None:
        """绘制游戏画面"""
        self.screen.fill(COLOR_WHITE)
        
        # 绘制标题
        self.ui.draw_title(self.screen)
        
        # 绘制游戏信息
        self.ui.draw_numbers(self.screen, self.game_logic.numbers)
        self.ui.draw_target(self.screen, self.game_logic.target)
        self.ui.draw_score(self.screen, self.game_logic.score)
        self.ui.draw_time(self.screen, self.game_logic.time_remaining)
        
        # 绘制提示和按钮
        if not self.game_over:
            self.ui.draw_prompt(self.screen)
            self.has_sol_button.draw(self.screen, self.font_small)
            self.no_sol_button.draw(self.screen, self.font_small)

        self.new_game_button.draw(self.screen, self.font_small)
        
        # 绘制消息
        self.ui.draw_message(self.screen)
        
        # 绘制游戏结束提示
        if self.game_over:
            game_over_text = pygame.font.Font(FONT_PATH, 40).render(
                "游戏结束！", True, COLOR_RED
            )
            self.screen.blit(
                game_over_text,
                (WINDOW_WIDTH // 2 - game_over_text.get_width() // 2, 480)
            )
        
        pygame.display.flip()
    
    def run(self) -> None:
        """运行游戏主循环"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
        
        pygame.quit()
        sys.exit()


def main():
    """程序入口"""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
