# 关卡波次系统模块
# UTF-8编码

import pygame
import random
from config import *
from monster import Monster

class WaveSystem:
    """关卡波次系统"""
    
    def __init__(self, monster_manager):
        """初始化波次系统"""
        self.monster_manager = monster_manager
        
        # 波次状态
        self.current_wave = 0
        self.max_waves = len(WAVE_CONFIG)
        self.wave_active = False
        self.wave_complete = False
        
        # 波次计时器
        self.wave_start_time = 0
        self.next_spawn_time = {}
        
        # 波次配置
        self.current_wave_config = None
        self.spawn_queue = []
        
    def start_wave(self, wave_number):
        """开始指定波次"""
        if wave_number > self.max_waves:
            return False
            
        self.current_wave = wave_number
        self.wave_active = True
        self.wave_complete = False
        self.wave_start_time = pygame.time.get_ticks()
        
        # 获取波次配置
        if wave_number in WAVE_CONFIG:
            self.current_wave_config = WAVE_CONFIG[wave_number]
        else:
            # 默认配置
            self.current_wave_config = {
                "monsters": [{"type": "slime", "count": 3, "interval": 2000}],
                "is_boss_wave": False
            }
            
        # 准备生成队列
        self._prepare_spawn_queue()
        
        print(f"开始第 {wave_number} 波!")
        if self.current_wave_config["is_boss_wave"]:
            print("这是Boss波次!")
            
        return True
        
    def _prepare_spawn_queue(self):
        """准备生成队列"""
        self.spawn_queue = []
        self.next_spawn_time = {}
        
        current_time = pygame.time.get_ticks()
        
        for i, monster_config in enumerate(self.current_wave_config["monsters"]):
            monster_type = monster_config["type"]
            count = monster_config["count"]
            interval = monster_config["interval"]
            delay = monster_config.get("delay", 0)
            
            # 计算每个怪物的生成时间
            for j in range(count):
                spawn_time = current_time + delay + j * interval
                self.spawn_queue.append({
                    "type": monster_type,
                    "spawn_time": spawn_time,
                    "index": i
                })
                
        # 按生成时间排序
        self.spawn_queue.sort(key=lambda x: x["spawn_time"])
        
    def update(self):
        """更新波次系统"""
        if not self.wave_active:
            return
            
        current_time = pygame.time.get_ticks()
        
        # 检查是否有怪物需要生成
        for spawn_info in self.spawn_queue[:]:
            if current_time >= spawn_info["spawn_time"]:
                self._spawn_monster(spawn_info["type"])
                self.spawn_queue.remove(spawn_info)
                
        # 检查波次是否完成
        if not self.spawn_queue and self.monster_manager.get_alive_count() == 0:
            self.wave_complete = True
            self.wave_active = False
            
    def _spawn_monster(self, monster_type):
        """生成怪物"""
        # 确定生成位置（屏幕边缘随机位置）
        spawn_side = random.choice(["left", "right", "top"])
        
        if spawn_side == "left":
            x = -50
            y = random.randint(100, SCREEN_HEIGHT - 300)
        elif spawn_side == "right":
            x = SCREEN_WIDTH + 50
            y = random.randint(100, SCREEN_HEIGHT - 300)
        else:  # top
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = -50
            
        # 确定是否是Boss
        is_boss = monster_type in BOSS_TYPES
        
        # 生成怪物
        self.monster_manager.spawn_monster(x, y, monster_type, is_boss)
        
        print(f"生成了 {'Boss: ' if is_boss else ''}{monster_type}")
        
    def is_wave_complete(self):
        """检查波次是否完成"""
        return self.wave_complete
        
    def is_wave_active(self):
        """检查波次是否进行中"""
        return self.wave_active
        
    def get_current_wave(self):
        """获取当前波次"""
        return self.current_wave
        
    def get_max_waves(self):
        """获取最大波次"""
        return self.max_waves
        
    def get_remaining_monsters(self):
        """获取剩余怪物数量"""
        return len(self.spawn_queue) + self.monster_manager.get_alive_count()
        
    def is_boss_wave(self):
        """检查当前是否是Boss波次"""
        if self.current_wave_config:
            return self.current_wave_config.get("is_boss_wave", False)
        return False
        
    def reset(self):
        """重置波次系统"""
        self.current_wave = 0
        self.wave_active = False
        self.wave_complete = False
        self.spawn_queue = []
        self.current_wave_config = None
        self.monster_manager.clear()
        
    def draw_ui(self, surface):
        """绘制波次UI"""
        # 波次信息
        wave_text = f"波次: {self.current_wave}/{self.max_waves}"
        draw_text(surface, wave_text, 24, SCREEN_WIDTH // 2, 30, WHITE, center=True)
        
        # 剩余怪物
        remaining_text = f"剩余怪物: {self.get_remaining_monsters()}"
        draw_text(surface, remaining_text, 18, SCREEN_WIDTH // 2, 60, LIGHT_GRAY, center=True)
        
        # Boss波次提示
        if self.is_boss_wave() and self.wave_active:
            boss_text = "⚠ BOSS战 ⚠"
            draw_text(surface, boss_text, 32, SCREEN_WIDTH // 2, 100, RED, center=True)
            
        # 波次完成提示
        if self.wave_complete:
            complete_text = f"第 {self.current_wave} 波完成!"
            draw_text(surface, complete_text, 36, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50, GREEN, center=True)
            continue_text = "按空格继续下一波"
            draw_text(surface, continue_text, 24, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20, YELLOW, center=True)

# 导入绘制函数
from utils import draw_text
