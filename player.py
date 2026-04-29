# 玩家法师类
# UTF-8编码

import pygame
from config import *
from utils import *
from resource_loader import resource_loader

class Player:
    """玩家法师类"""
    
    def __init__(self, x, y):
        """初始化玩家"""
        self.x = x
        self.y = y
        self.width = PLAYER_SIZE
        self.height = PLAYER_SIZE
        self.rect = pygame.Rect(x, y, self.width, self.height)
        
        # 基础属性
        self.max_hp = PLAYER_MAX_HP
        self.current_hp = self.max_hp
        self.max_mp = PLAYER_MAX_MP
        self.current_mp = self.max_mp
        self.mp_regen = PLAYER_MP_REGEN
        self.speed = PLAYER_SPEED
        
        # 状态
        self.alive = True
        self.invincible = False
        self.invincible_timer = 0
        
        # 移动方向
        self.dx = 0
        self.dy = 0
        
        # 技能系统
        self.selected_elements = []
        self.skill_cooldowns = {}
        self.last_skill_time = {}
        
        # 加载图像
        self.image = resource_loader.get_player_image()
        
    def update(self, dt):
        """更新玩家状态"""
        if not self.alive:
            return
        
        # 恢复法力值
        self.current_mp = min(self.current_mp + self.mp_regen * dt / 1000, self.max_mp)
        
        # 更新无敌时间
        if self.invincible:
            self.invincible_timer -= dt
            if self.invincible_timer <= 0:
                self.invincible = False
                self.invincible_timer = 0
        
        # 更新技能冷却
        current_time = pygame.time.get_ticks()
        for skill_name, cooldown_end in list(self.last_skill_time.items()):
            if current_time >= cooldown_end:
                if skill_name in self.skill_cooldowns:
                    del self.skill_cooldowns[skill_name]
        
        # 更新位置
        self._move()
        
        # 更新碰撞矩形
        self.rect.x = self.x
        self.rect.y = self.y
        
    def _move(self):
        """处理移动"""
        # 应用速度
        self.x += self.dx * self.speed
        self.y += self.dy * self.speed
        
        # 边界检查
        if self.x < 0:
            self.x = 0
        elif self.x > SCREEN_WIDTH - self.width:
            self.x = SCREEN_WIDTH - self.width
            
        if self.y < 0:
            self.y = 0
        elif self.y > SCREEN_HEIGHT - self.height - 150:
            self.y = SCREEN_HEIGHT - self.height - 150
            
    def handle_input(self, event):
        """处理键盘输入"""
        if event.type == pygame.KEYDOWN:
            # 移动
            if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                self.dx = -1
            elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                self.dx = 1
            elif event.key == pygame.K_UP or event.key == pygame.K_w:
                self.dy = -1
            elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                self.dy = 1
            
            # 元素选择
            elif event.key == pygame.K_1:
                self._toggle_element(ELEMENT_FIRE)
            elif event.key == pygame.K_2:
                self._toggle_element(ELEMENT_ICE)
            elif event.key == pygame.K_3:
                self._toggle_element(ELEMENT_THUNDER)
            
            # 释放技能
            elif event.key == pygame.K_SPACE:
                return self._cast_skill()
                
        elif event.type == pygame.KEYUP:
            # 停止移动
            if event.key == pygame.K_LEFT or event.key == pygame.K_a or \
               event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                self.dx = 0
            elif event.key == pygame.K_UP or event.key == pygame.K_w or \
                 event.key == pygame.K_DOWN or event.key == pygame.K_s:
                self.dy = 0
                
        return None
        
    def _toggle_element(self, element):
        """切换元素选择状态"""
        if element in self.selected_elements:
            self.selected_elements.remove(element)
        else:
            # 最多选择3个元素
            if len(self.selected_elements) < 3:
                self.selected_elements.append(element)
                
    def _cast_skill(self):
        """释放技能"""
        if not self.selected_elements:
            return None
            
        # 对元素进行排序以匹配技能组合键
        elements_tuple = tuple(sorted(self.selected_elements))
        
        # 检查是否有对应的技能
        if elements_tuple not in SKILL_COMBINATIONS:
            # 尝试不排序的版本
            if tuple(self.selected_elements) not in SKILL_COMBINATIONS:
                return None
            elements_tuple = tuple(self.selected_elements)
            
        skill_config = SKILL_COMBINATIONS[elements_tuple]
        
        # 检查冷却
        current_time = pygame.time.get_ticks()
        skill_name = skill_config["name"]
        
        if skill_name in self.last_skill_time:
            if current_time < self.last_skill_time[skill_name]:
                # 技能还在冷却中
                return None
                
        # 检查法力值
        if self.current_mp < skill_config["mp_cost"]:
            return None
            
        # 扣除法力值
        self.current_mp -= skill_config["mp_cost"]
        
        # 设置冷却
        self.last_skill_time[skill_name] = current_time + skill_config["cooldown"]
        self.skill_cooldowns[skill_name] = {
            "remaining": skill_config["cooldown"],
            "total": skill_config["cooldown"]
        }
        
        # 清空已选元素
        self.selected_elements = []
        
        # 返回技能配置，让游戏主循环创建法术投射物
        return {
            "config": skill_config,
            "elements": elements_tuple,
            "start_pos": (self.x + self.width // 2, self.y + self.height // 2)
        }
        
    def take_damage(self, damage):
        """受到伤害"""
        if self.invincible:
            return False
            
        self.current_hp -= damage
        
        # 短暂无敌
        self.invincible = True
        self.invincible_timer = 500  # 0.5秒无敌
        
        if self.current_hp <= 0:
            self.current_hp = 0
            self.alive = False
            
        return True
        
    def get_remaining_cooldown(self, skill_name):
        """获取技能剩余冷却时间"""
        current_time = pygame.time.get_ticks()
        if skill_name in self.last_skill_time:
            remaining = self.last_skill_time[skill_name] - current_time
            return max(0, remaining)
        return 0
        
    def draw(self, surface):
        """绘制玩家"""
        if not self.alive:
            return
            
        # 无敌闪烁效果
        if self.invincible:
            # 每100ms闪烁一次
            if int(pygame.time.get_ticks() / 100) % 2 == 0:
                # 绘制半透明
                temp_surface = fade_surface(self.image, 128)
                surface.blit(temp_surface, (self.x, self.y))
                return
                
        # 正常绘制
        surface.blit(self.image, (self.x, self.y))
        
        # 绘制血条和法力条
        bar_x = self.x + self.width // 2 - 30
        bar_y = self.y - 30
        
        draw_health_bar(surface, bar_x, bar_y, self.current_hp, self.max_hp, 60, 8)
        draw_mana_bar(surface, bar_x, bar_y + 12, self.current_mp, self.max_mp, 60, 6)
        
    def draw_ui(self, surface):
        """绘制玩家UI"""
        # 绘制已选元素
        for i, element in enumerate(self.selected_elements):
            icon = resource_loader.get_element_icon(element)
            if icon:
                x = 50 + i * 60
                y = SCREEN_HEIGHT - 130
                surface.blit(icon, (x, y))
                # 绘制选中边框
                pygame.draw.rect(surface, WHITE, (x, y, 50, 50), 3)
                
        # 绘制元素选择区域
        elements = [ELEMENT_FIRE, ELEMENT_ICE, ELEMENT_THUNDER]
        element_names = {ELEMENT_FIRE: "火", ELEMENT_ICE: "冰", ELEMENT_THUNDER: "雷"}
        key_hints = ["1", "2", "3"]
        
        for i, element in enumerate(elements):
            icon = resource_loader.get_element_icon(element)
            x = 50 + i * 70
            y = SCREEN_HEIGHT - 70
            
            # 绘制背景
            if element in self.selected_elements:
                pygame.draw.rect(surface, ELEMENT_COLORS[element], (x - 5, y - 5, 60, 60), 3)
            else:
                pygame.draw.rect(surface, DARK_GRAY, (x - 5, y - 5, 60, 60), 2)
                
            # 绘制图标
            if icon:
                surface.blit(icon, (x, y))
                
            # 绘制按键提示
            draw_text(surface, key_hints[i], 16, x + 25, y + 55, WHITE, center=True)
            draw_text(surface, element_names[element], 12, x + 25, y + 68, LIGHT_GRAY, center=True)
            
        # 绘制技能释放提示
        if self.selected_elements:
            elements_tuple = tuple(sorted(self.selected_elements))
            if elements_tuple in SKILL_COMBINATIONS:
                skill_config = SKILL_COMBINATIONS[elements_tuple]
                hint_text = f"按空格释放: {skill_config['name']}"
                draw_text(surface, hint_text, 18, 350, SCREEN_HEIGHT - 60, YELLOW)
                mp_text = f"消耗法力: {skill_config['mp_cost']}"
                draw_text(surface, mp_text, 14, 350, SCREEN_HEIGHT - 40, LIGHT_GRAY)
            else:
                draw_text(surface, "无效的元素组合", 14, 350, SCREEN_HEIGHT - 60, RED)
                
        # 绘制血条和法力条（屏幕顶部）
        draw_text(surface, "生命值", 16, 20, 20, WHITE)
        draw_health_bar(surface, 80, 20, self.current_hp, self.max_hp, 200, 20)
        hp_text = f"{int(self.current_hp)}/{self.max_hp}"
        draw_text(surface, hp_text, 14, 180, 23, WHITE, center=True)
        
        draw_text(surface, "法力值", 16, 20, 50, BLUE)
        draw_mana_bar(surface, 80, 50, self.current_mp, self.max_mp, 200, 16)
        mp_text = f"{int(self.current_mp)}/{self.max_mp}"
        draw_text(surface, mp_text, 14, 180, 53, WHITE, center=True)
