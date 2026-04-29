# 法术系统模块
# UTF-8编码

import pygame
import math
from config import *
from utils import *
from resource_loader import resource_loader

class SpellProjectile:
    """法术投射物类"""
    
    def __init__(self, start_pos, target_pos, skill_config, elements):
        """初始化法术投射物"""
        self.start_x, self.start_y = start_pos
        self.target_x, self.target_y = target_pos
        
        # 技能配置
        self.config = skill_config
        self.elements = elements
        
        # 基本属性
        self.damage = skill_config["damage"]
        self.speed = skill_config["speed"]
        self.range = skill_config["range"]
        self.cooldown = skill_config["cooldown"]
        
        # 范围攻击
        self.is_aoe = "aoe_radius" in skill_config
        self.aoe_radius = skill_config.get("aoe_radius", 0)
        
        # 状态效果
        self.effects = self._parse_effects(skill_config)
        
        # 位置和移动
        self.x = self.start_x
        self.y = self.start_y
        
        # 计算方向
        dx = self.target_x - self.start_x
        dy = self.target_y - self.start_y
        self.dx, self.dy = normalize_vector(dx, dy)
        
        # 计算旋转角度
        self.angle = math.atan2(self.dy, self.dx)
        
        # 状态
        self.alive = True
        self.distance_traveled = 0
        
        # 加载图像
        self.image = self._load_spell_image()
        self.width = self.image.get_width() if self.image else 20
        self.height = self.image.get_height() if self.image else 20
        self.rect = pygame.Rect(
            self.x - self.width // 2, 
            self.y - self.height // 2, 
            self.width, 
            self.height
        )
        
        # 粒子效果
        self.particles = []
        self._create_particles()
        
    def _parse_effects(self, config):
        """解析技能效果"""
        effects = {}
        
        # 减速效果
        if "slow_effect" in config:
            effects["slow"] = {
                "factor": config["slow_effect"],
                "duration": config.get("slow_duration", 2000)
            }
            
        # 冻结效果
        if "freeze_chance" in config:
            effects["freeze"] = {
                "chance": config["freeze_chance"],
                "duration": config.get("freeze_duration", 1500)
            }
            
        # 眩晕效果
        if "stun_duration" in config:
            effects["stun"] = {
                "duration": config["stun_duration"]
            }
            
        # 燃烧效果
        if "burn_damage" in config:
            effects["burn"] = {
                "damage": config["burn_damage"],
                "duration": config.get("burn_duration", 3000)
            }
            
        return effects
        
    def _load_spell_image(self):
        """加载法术图像"""
        # 根据元素组合选择对应的法术图像
        elements_sorted = tuple(sorted(self.elements))
        
        spell_image_map = {
            (ELEMENT_FIRE,): "fireball",
            (ELEMENT_ICE,): "ice_arrow",
            (ELEMENT_THUNDER,): "thunder",
            (ELEMENT_FIRE, ELEMENT_ICE): "steam",
            (ELEMENT_FIRE, ELEMENT_THUNDER): "fire_thunder",
            (ELEMENT_ICE, ELEMENT_THUNDER): "ice_thunder",
            (ELEMENT_FIRE, ELEMENT_ICE, ELEMENT_THUNDER): "element_storm"
        }
        
        spell_name = spell_image_map.get(elements_sorted, "fireball")
        return resource_loader.get_spell_image(spell_name)
        
    def _create_particles(self):
        """创建粒子效果"""
        # 根据元素创建不同颜色的粒子
        # 限制粒子数量以优化性能
        element_count = len(self.elements)
        
        # 单元素技能：2个粒子
        # 双元素技能：每个元素1个粒子（共2个）
        # 三元素技能：每个元素1个粒子（共3个）- 比原来减少很多
        particles_per_element = 1 if element_count >= 2 else 2
        
        for element in self.elements:
            color = ELEMENT_COLORS.get(element, WHITE)
            for _ in range(particles_per_element):
                particle = {
                    "x": self.x,
                    "y": self.y,
                    "dx": (random() - 0.5) * 4,
                    "dy": (random() - 0.5) * 4,
                    "life": 15,  # 缩短粒子寿命
                    "max_life": 15,
                    "color": color,
                    "size": 3
                }
                self.particles.append(particle)
                
    def update(self, dt):
        """更新法术投射物"""
        if not self.alive:
            return
            
        # 移动
        move_x = self.dx * self.speed
        move_y = self.dy * self.speed
        
        self.x += move_x
        self.y += move_y
        
        # 更新移动距离
        self.distance_traveled += math.sqrt(move_x ** 2 + move_y ** 2)
        
        # 检查是否超出射程
        if self.distance_traveled >= self.range:
            self.alive = False
            return
            
        # 检查边界
        if self.x < 0 or self.x > SCREEN_WIDTH or self.y < 0 or self.y > SCREEN_HEIGHT:
            self.alive = False
            return
            
        # 更新碰撞矩形
        self.rect.x = self.x - self.width // 2
        self.rect.y = self.y - self.height // 2
        
        # 更新粒子
        self._update_particles()
        
    def _update_particles(self):
        """更新粒子效果"""
        # 最大粒子数量限制
        MAX_PARTICLES = 12  # 大幅减少最大粒子数量
        
        for particle in self.particles[:]:
            particle["x"] += particle["dx"]
            particle["y"] += particle["dy"]
            particle["life"] -= 1
            
            if particle["life"] <= 0:
                self.particles.remove(particle)
            else:
                # 大幅降低新粒子生成频率（从30%降到5%）
                # 并且检查粒子数量限制
                if len(self.particles) < MAX_PARTICLES and random() < 0.05:
                    new_particle = {
                        "x": self.x,
                        "y": self.y,
                        "dx": (random() - 0.5) * 2,  # 降低速度
                        "dy": (random() - 0.5) * 2,
                        "life": 10,  # 缩短寿命
                        "max_life": 10,
                        "color": particle["color"],
                        "size": 2
                    }
                    self.particles.append(new_particle)
                    
    def draw(self, surface):
        """绘制法术投射物"""
        if not self.alive:
            return
            
        # 绘制粒子
        for particle in self.particles:
            alpha = int(255 * (particle["life"] / particle["max_life"]))
            color = (*particle["color"][:3], alpha)
            pygame.draw.circle(
                surface, 
                color, 
                (int(particle["x"]), int(particle["y"])), 
                particle["size"]
            )
            
        # 绘制法术图像
        if self.image:
            # 旋转图像
            rotated_image = pygame.transform.rotate(self.image, -math.degrees(self.angle))
            rotated_rect = rotated_image.get_rect(center=(self.x, self.y))
            surface.blit(rotated_image, rotated_rect.topleft)
        else:
            # 绘制圆形作为备用
            pygame.draw.circle(surface, ORANGE, (int(self.x), int(self.y)), 10)
            
    def check_collision_with_monster(self, monster):
        """检查与怪物的碰撞"""
        if not self.alive or not monster.alive:
            return False
            
        # 圆形碰撞检测
        spell_center = (self.x, self.y)
        monster_center = (
            monster.x + monster.width // 2,
            monster.y + monster.height // 2
        )
        
        spell_radius = self.width // 2
        monster_radius = monster.size // 2
        
        return check_collision_circle(spell_center, spell_radius, monster_center, monster_radius)
        
    def get_aoe_damage_targets(self, monsters):
        """获取范围攻击的目标"""
        if not self.is_aoe:
            return []
            
        targets = []
        spell_center = (self.x, self.y)
        
        for monster in monsters:
            if not monster.alive:
                continue
                
            monster_center = (
                monster.x + monster.width // 2,
                monster.y + monster.height // 2
            )
            
            if check_collision_circle(spell_center, self.aoe_radius, monster_center, monster.size // 2):
                targets.append(monster)
                
        return targets

# 导入random用于粒子效果
from random import random

class SpellManager:
    """法术管理器"""
    
    def __init__(self):
        """初始化法术管理器"""
        self.projectiles = []
        self.explosions = []
        
    def cast_spell(self, start_pos, target_pos, skill_config, elements):
        """释放法术"""
        projectile = SpellProjectile(start_pos, target_pos, skill_config, elements)
        self.projectiles.append(projectile)
        return projectile
        
    def update(self, dt, monsters):
        """更新所有法术"""
        # 更新投射物
        for projectile in self.projectiles[:]:
            projectile.update(dt)
            
            if not projectile.alive:
                # 创建爆炸效果
                if projectile.is_aoe:
                    self._create_explosion(projectile.x, projectile.y, projectile.aoe_radius, projectile.elements)
                self.projectiles.remove(projectile)
                continue
                
            # 检查与怪物的碰撞
            for monster in monsters:
                if projectile.check_collision_with_monster(monster):
                    if projectile.is_aoe:
                        # 范围攻击
                        targets = projectile.get_aoe_damage_targets(monsters)
                        for target in targets:
                            target.take_damage(projectile.damage, projectile.effects)
                        self._create_explosion(projectile.x, projectile.y, projectile.aoe_radius, projectile.elements)
                    else:
                        # 单体攻击
                        monster.take_damage(projectile.damage, projectile.effects)
                        
                    projectile.alive = False
                    break
                    
        # 更新爆炸效果
        for explosion in self.explosions[:]:
            explosion["life"] -= 1
            if explosion["life"] <= 0:
                self.explosions.remove(explosion)
                
    def _create_explosion(self, x, y, radius, elements):
        """创建爆炸效果"""
        # 获取主要元素颜色
        if elements:
            color = ELEMENT_COLORS.get(elements[0], WHITE)
        else:
            color = WHITE
            
        explosion = {
            "x": x,
            "y": y,
            "radius": radius,
            "max_radius": radius,
            "life": 30,
            "max_life": 30,
            "color": color
        }
        self.explosions.append(explosion)
        
    def draw(self, surface):
        """绘制所有法术"""
        # 绘制爆炸效果
        for explosion in self.explosions:
            progress = 1 - (explosion["life"] / explosion["max_life"])
            current_radius = int(explosion["max_radius"] * progress)
            alpha = int(255 * (1 - progress))
            
            # 绘制多层爆炸圆
            for i in range(3):
                layer_radius = current_radius - i * 10
                if layer_radius > 0:
                    layer_alpha = int(alpha * (1 - i * 0.3))
                    color = (*explosion["color"][:3], layer_alpha)
                    pygame.draw.circle(
                        surface, 
                        color, 
                        (int(explosion["x"]), int(explosion["y"])), 
                        layer_radius,
                        3 - i
                    )
                    
        # 绘制投射物
        for projectile in self.projectiles:
            projectile.draw(surface)
            
    def clear(self):
        """清除所有法术"""
        self.projectiles.clear()
        self.explosions.clear()
