# 游戏核心逻辑

import random
from itertools import permutations, combinations
from typing import List, Tuple, Optional


class GameLogic:
    """24 Game 游戏逻辑处理"""
    
    def __init__(self):
        self.numbers: List[int] = []
        self.target = 24
        self.operators = ['+', '-', '*', '/']
        self.solution: Optional[str] = None
        self.score = 0
        self.time_remaining = 180
        
    def generate_numbers(self) -> List[int]:
        """生成四个随机数字 (1-9)，随机保证有解或无解"""
        should_have_solution = random.choice([True, False])
        for _ in range(100):
            self.numbers = [random.randint(1, 9) for _ in range(4)]
            self._find_solution()
            if (self.solution is not None) == should_have_solution:
                break
        return self.numbers
    
    def _find_solution(self) -> None:
        """寻找一个解法（用于验证该组数字有解）"""
        for perm in permutations(self.numbers):
            for ops in self._get_operator_combinations():
                try:
                    result = self._evaluate(list(perm), ops)
                    if abs(result - self.target) < 1e-9:
                        self.solution = f"{perm[0]}{ops[0]}{perm[1]}{ops[1]}{perm[2]}{ops[2]}{perm[3]}"
                        return
                except:
                    continue
        self.solution = None
    
    def _get_operator_combinations(self):
        """获取所有运算符组合"""
        for op1 in self.operators:
            for op2 in self.operators:
                for op3 in self.operators:
                    yield [op1, op2, op3]
    
    def _evaluate(self, numbers: List[float], operators: List[str]) -> float:
        """计算表达式的值，遵循运算顺序"""
        nums = numbers.copy()
        ops = operators.copy()
        
        # 先处理 * 和 /
        i = 0
        while i < len(ops):
            if ops[i] == '*':
                nums[i] = nums[i] * nums[i + 1]
                nums.pop(i + 1)
                ops.pop(i)
            elif ops[i] == '/':
                if nums[i + 1] == 0:
                    raise ValueError("除以零")
                nums[i] = nums[i] / nums[i + 1]
                nums.pop(i + 1)
                ops.pop(i)
            else:
                i += 1
        
        # 再处理 + 和 -
        result = nums[0]
        for i, op in enumerate(ops):
            if op == '+':
                result += nums[i + 1]
            elif op == '-':
                result -= nums[i + 1]
        
        return result
    
    @property
    def has_solution(self) -> bool:
        """判断当前数字组合是否有解"""
        return self.solution is not None

    def check_answer(self, user_says_has_solution: bool) -> bool:
        """验证用户判断是否正确"""
        return user_says_has_solution == (self.solution is not None)
    
    def add_score(self, points: int) -> None:
        """添加分数"""
        self.score += points
    
    def update_time(self, delta_time: float) -> None:
        """更新剩余时间"""
        self.time_remaining = max(0, self.time_remaining - delta_time)
    
    def is_time_up(self) -> bool:
        """检查时间是否用完"""
        return self.time_remaining <= 0
    
    def reset_game(self) -> None:
        """重置游戏"""
        self.score = 0
        self.time_remaining = 180
        self.generate_numbers()
