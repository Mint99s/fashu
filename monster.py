# 怪物类模块
# UTF-8编码

import pygame
import random
from config import *
from utils import *
from resource_loader import resource_loader

class Monster:
    """基础怪物类"""
    
    def __init__(self, x, y, monster_type, is_boss=False):
        """初始化怪物"""
        self.x = x
        self.y = y
        self.monster_type = monster_type
        self.is_boss = is_boss
        
        # 获取怪物配置
        if is_boss:
            config = BOSS_TYPES[monster_type]
        else:
            config = MONSTER_TYPES[monster_type]
            
        self.max_hp = config["hp"]
        self.current_hp = self.max_hp
        self.damage = config["damage"]
        self.speed = config["speed"]
        self.size = config["size"]
        self.color = config["color"]
        
        # 碰撞矩形
        self.width = self.size
        self.height = self.size
        self.rect = pygame.Rect(x, y, self.width, self.height)
        
        # 状态
        self.alive = True
        self.frozen = False
        self.frozen_timer = 0
        self.slowed = False
        self.slow_timer = 0
        self.slow_factor = 1.0
        self.stunned = False
        self.stun_timer = 0
        self.burning = False
        self.burn_timer = 0
        self.burn_damage = 0
        self.last_burn_tick = 0
        
        # AI状态
        self.ai_state = "idle"
        self.ai_timer = 0
        self.ai_target_x = x
        self.ai_target_y = y
        
        # 攻击冷却
        self.attack_cooldown = 1500 if not is_boss else 2000
        self.last_attack_time = 0
        
        # 加载图像
        self.image = resource_loader.get_monster_image(monster_type, is_boss)
        
    def update(self, dt, player_pos):
        """更新怪物状态"""
        if not self.alive:
            return
            
        # 更新状态效果
        self._update_status_effects(dt)
        
        # 燃烧伤害
        if self.burning:
            current_time = pygame.time.get_ticks()
            if current_time - self.last_burn_tick > 500:
                self.current_hp -= self.burn_damage
                self.last_burn_tick = current_time
                if self.current_hp <= 0:
                    self.current_hp = 0
                    self.alive = False
                    return
        
        # 眩晕时不移动
        if self.stunned:
            return
            
        # AI行为
        self._update_ai(dt, player_pos)
        
        # 更新碰撞矩形
        self.rect.x = self.x
        self.rect.y = self.y
        
    def _update_status_effects(self, dt):
        """更新状态效果"""
        # 冻结效果
        if self.frozen:
            self.frozen_timer -= dt
            if self.frozen_timer <= 0:
                self.frozen = False
                self.frozen_timer = 0
                
        # 减速效果
        if self.slowed:
            self.slow_timer -= dt
            if self.slow_timer <= 0:
                self.slowed = False
                self.slow_timer = 0
                self.slow_factor = 1.0
                
        # 眩晕效果
        if self.stunned:
            self.stun_timer -= dt
            if self.stun_timer <= 0:
                self.stunned = False
                self.stun_timer = 0
                
        # 燃烧效果
        if self.burning:
            self.burn_timer -= dt
            if self.burn_timer <= 0:
                self.burning = False
                self.burn_timer = 0
                self.burn_damage = 0
                
    def _update_ai(self, dt, player_pos):
        """更新AI行为"""
        current_time = pygame.time.get_ticks()
        
        # 计算到玩家的距离
        dist_to_player = get_distance(
            (self.x + self.width // 2, self.y + self.height // 2),
            player_pos
        )
        
        # 如果距离玩家足够近，尝试攻击
        attack_range = self.size + 20
        if dist_to_player < attack_range:
            if current_time - self.last_attack_time > self.attack_cooldown:
                self._prepare_attack(current_time)
            return
            
        # 移动向玩家
        self._move_towards_player(player_pos)
        
    def _move_towards_player(self, player_pos):
        """向玩家移动"""
        monster_center = (self.x + self.width // 2, self.y + self.height // 2)
        player_center = player_pos
        
        dx = player_center[0] - monster_center[0]
        dy = player_center[1] - monster_center[1]
        
        # 归一化方向
        dx, dy = normalize_vector(dx, dy)
        
        # 应用速度（考虑减速效果）
        actual_speed = self.speed * self.slow_factor
        self.x += dx * actual_speed
        self.y += dy * actual_speed
        
        # 边界检查
        if self.x < 0:
            self.x = 0
        elif self.x > SCREEN_WIDTH - self.width:
            self.x = SCREEN_WIDTH - self.width
            
        if self.y < 0:
            self.y = 0
        elif self.y > SCREEN_HEIGHT - self.height - 150:
            self.y = SCREEN_HEIGHT - self.height - 150
            
    def _prepare_attack(self, current_time):
        """准备攻击"""
        self.last_attack_time = current_time
        # 实际攻击由游戏主循环检测并处理
        
    def can_attack(self, player_pos):
        """检查是否可以攻击玩家"""
        if not self.alive or self.stunned:
            return False
            
        monster_center = (self.x + self.width // 2, self.y + self.height // 2)
        dist = get_distance(monster_center, player_pos)
        attack_range = self.size + 20
        
        current_time = pygame.time.get_ticks()
        return dist < attack_range and current_time - self.last_attack_time > self.attack_cooldown
        
    def take_damage(self, damage, effects=None):
        """受到伤害"""
        if not self.alive:
            return False
            
        self.current_hp -= damage
        
        # 应用状态效果
        if effects:
            self._apply_effects(effects)
            
        if self.current_hp <= 0:
            self.current_hp = 0
            self.alive = False
            return True  # 死亡
            
        return False
        
    def _apply_effects(self, effects):
        """应用状态效果"""
        # 减速效果
        if "slow" in effects:
            self.slowed = True
            self.slow_factor = effects["slow"].get("factor", 0.5)
            self.slow_timer = effects["slow"].get("duration", 2000)
            
        # 冻结效果
        if "freeze" in effects:
            freeze_chance = effects["freeze"].get("chance", 0.3)
            if random.random() < freeze_chance:
                self.frozen = True
                self.frozen_timer = effects["freeze"].get("duration", 1500)
                
        # 眩晕效果
        if "stun" in effects:
            self.stunned = True
            self.stun_timer = effects["stun"].get("duration", 500)
            
        # 燃烧效果
        if "burn" in effects:
            self.burning = True
            self.burn_damage = effects["burn"].get("damage", 5)
            self.burn_timer = effects["burn"].get("duration", 3000)
            self.last_burn_tick = pygame.time.get_ticks()
            
    def draw(self, surface):
        """绘制怪物"""
        if not self.alive:
            return
            
        # 根据状态效果调整颜色
        if self.frozen:
            # 冻结效果：蓝色调
            temp_surface = self.image.copy()
            temp_surface.fill((100, 200, 255, 100), special_flags=pygame.BLEND_RGBA_ADD)
            surface.blit(temp_surface, (self.x, self.y))
        elif self.burning:
            # 燃烧效果：红色调
            temp_surface = self.image.copy()
            temp_surface.fill((255, 100, 0, 100), special_flags=pygame.BLEND_RGBA_ADD)
            surface.blit(temp_surface, (self.x, self.y))
        else:
            surface.blit(self.image, (self.x, self.y))
            
        # 绘制血条
        bar_width = min(self.size, 80)
        bar_x = self.x + (self.width - bar_width) // 2
        bar_y = self.y - 20
        
        if self.is_boss:
            # Boss的血条更长
            bar_width = min(self.size, 120)
            bar_x = self.x + (self.width - bar_width) // 2
            draw_health_bar(surface, bar_x, bar_y, self.current_hp, self.max_hp, bar_width, 12, ORANGE)
        else:
            draw_health_bar(surface, bar_x, bar_y, self.current_hp, self.max_hp, bar_width, 8)
            
        # 绘制状态效果指示器
        effect_x = self.x + self.width // 2 - 20
        effect_y = self.y - 35
        effect_count = 0
        
        if self.frozen:
            pygame.draw.circle(surface, CYAN, (effect_x + effect_count * 15, effect_y), 5)
            effect_count += 1
        if self.slowed:
            pygame.draw.circle(surface, BLUE, (effect_x + effect_count * 15, effect_y), 5)
            effect_count += 1
        if self.stunned:
            pygame.draw.circle(surface, YELLOW, (effect_x + effect_count * 15, effect_y), 5)
            effect_count += 1
        if self.burning:
            pygame.draw.circle(surface, ORANGE, (effect_x + effect_count * 15, effect_y), 5)
            effect_count += 1

class MonsterManager:
    """怪物管理器"""
    
    def __init__(self):
        """初始化怪物管理器"""
        self.monsters = []
        
    def spawn_monster(self, x, y, monster_type, is_boss=False):
        """生成怪物"""
        monster = Monster(x, y, monster_type, is_boss)
        self.monsters.append(monster)
        return monster
        
    def update(self, dt, player_pos):
        """更新所有怪物"""
        for monster in self.monsters[:]:
            monster.update(dt, player_pos)
            if not monster.alive:
                self.monsters.remove(monster)
                
    def draw(self, surface):
        """绘制所有怪物"""
        for monster in self.monsters:
            monster.draw(surface)
            
    def get_all_monsters(self):
        """获取所有怪物"""
        return self.monsters
        
    def get_alive_count(self):
        """获取存活怪物数量"""
        return len(self.monsters)
        
    def clear(self):
        """清除所有怪物"""
        self.monsters.clear()
