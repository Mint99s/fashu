# 资源加载模块
# UTF-8编码

import pygame
import os
from config import *
from utils import load_image, create_placeholder_image

class ResourceLoader:
    """资源加载器，负责加载和管理游戏资源"""
    
    def __init__(self):
        self.images = {}
        self.sprites = {}
        self.effects = {}
        
    def load_all_resources(self):
        """加载所有游戏资源"""
        print("正在加载游戏资源...")
        
        # 加载玩家角色
        self._load_player_resources()
        
        # 加载怪物资源
        self._load_monster_resources()
        
        # 加载元素图标
        self._load_element_icons()
        
        # 加载法术特效
        self._load_spell_effects()
        
        # 加载背景
        self._load_backgrounds()
        
        print("游戏资源加载完成!")
        
    def _load_player_resources(self):
        """加载玩家角色资源"""
        player_path = os.path.join(CHARACTERS_PATH, "mage.png")
        if os.path.exists(player_path):
            self.images["player"] = load_image(player_path, (PLAYER_SIZE, PLAYER_SIZE))
        else:
            # 创建占位符法师图像
            mage_surface = create_placeholder_image((PLAYER_SIZE, PLAYER_SIZE), PURPLE)
            # 绘制法师形状
            pygame.draw.rect(mage_surface, (100, 50, 150), (16, 20, 32, 40))
            pygame.draw.circle(mage_surface, (200, 180, 150), (32, 16), 12)
            pygame.draw.polygon(mage_surface, (80, 30, 120), [(32, 0), (16, 20), (48, 20)])
            self.images["player"] = mage_surface
            
    def _load_monster_resources(self):
        """加载怪物资源"""
        # 普通怪物
        for monster_type, config in MONSTER_TYPES.items():
            monster_path = os.path.join(MONSTERS_PATH, f"{monster_type}.png")
            size = config["size"]
            if os.path.exists(monster_path):
                self.images[f"monster_{monster_type}"] = load_image(monster_path, (size, size))
            else:
                # 创建占位符怪物图像
                monster_surface = create_placeholder_image((size, size), config["color"])
                # 绘制简单怪物形状
                pygame.draw.ellipse(monster_surface, config["color"], (5, size//4, size-10, size//2))
                pygame.draw.circle(monster_surface, RED, (size//3, size//2), 4)
                pygame.draw.circle(monster_surface, RED, (2*size//3, size//2), 4)
                self.images[f"monster_{monster_type}"] = monster_surface
                
        # Boss怪物
        for boss_type, config in BOSS_TYPES.items():
            boss_path = os.path.join(MONSTERS_PATH, f"{boss_type}.png")
            size = config["size"]
            if os.path.exists(boss_path):
                self.images[f"boss_{boss_type}"] = load_image(boss_path, (size, size))
            else:
                # 创建占位符Boss图像
                boss_surface = create_placeholder_image((size, size), config["color"])
                # 绘制Boss形状
                pygame.draw.ellipse(boss_surface, config["color"], (10, size//4, size-20, size//2))
                pygame.draw.polygon(boss_surface, ORANGE, [(size//2, 10), (size//3, size//4), (2*size//3, size//4)])
                pygame.draw.circle(boss_surface, YELLOW, (size//3, size//2), 6)
                pygame.draw.circle(boss_surface, YELLOW, (2*size//3, size//2), 6)
                self.images[f"boss_{boss_type}"] = boss_surface
                
    def _load_element_icons(self):
        """加载元素图标"""
        elements = {
            ELEMENT_FIRE: "fire.png",
            ELEMENT_ICE: "ice.png",
            ELEMENT_THUNDER: "thunder.png"
        }
        
        for element, filename in elements.items():
            icon_path = os.path.join(ELEMENTS_PATH, filename)
            if os.path.exists(icon_path):
                self.images[f"icon_{element}"] = load_image(icon_path, (50, 50))
            else:
                # 创建占位符元素图标
                icon_surface = create_placeholder_image((50, 50), ELEMENT_COLORS[element])
                color = ELEMENT_COLORS[element]
                
                if element == ELEMENT_FIRE:
                    # 火焰图标
                    pygame.draw.polygon(icon_surface, color, [(25, 5), (10, 45), (25, 35), (40, 45)])
                    pygame.draw.polygon(icon_surface, YELLOW, [(25, 15), (15, 40), (25, 32), (35, 40)])
                elif element == ELEMENT_ICE:
                    # 冰图标
                    pygame.draw.polygon(icon_surface, color, [(25, 5), (10, 25), (25, 45), (40, 25)])
                    pygame.draw.polygon(icon_surface, WHITE, [(25, 12), (17, 25), (25, 38), (33, 25)])
                elif element == ELEMENT_THUNDER:
                    # 雷图标
                    pygame.draw.polygon(icon_surface, color, [(30, 5), (15, 25), (28, 25), (20, 45), (35, 20), (22, 20)])
                
                self.images[f"icon_{element}"] = icon_surface
                
    def _load_spell_effects(self):
        """加载法术特效"""
        # 创建不同类型的法术特效
        spell_configs = {
            "fireball": {"color": ORANGE, "size": 30},
            "ice_arrow": {"color": CYAN, "size": 25},
            "thunder": {"color": YELLOW, "size": 35},
            "steam": {"color": (200, 200, 255), "size": 40},
            "fire_thunder": {"color": RED, "size": 45},
            "ice_thunder": {"color": (100, 200, 255), "size": 42},
            "element_storm": {"color": PURPLE, "size": 60}
        }
        
        for spell_name, config in spell_configs.items():
            spell_path = os.path.join(SPELLS_PATH, f"{spell_name}.png")
            if os.path.exists(spell_path):
                self.images[f"spell_{spell_name}"] = load_image(spell_path, (config["size"], config["size"]))
            else:
                # 创建占位符法术特效
                size = config["size"]
                spell_surface = create_surface_with_transparency(size, size)
                color = config["color"]
                
                # 绘制圆形渐变效果
                center = (size // 2, size // 2)
                radius = size // 2
                for i in range(radius, 0, -2):
                    alpha = int(255 * (i / radius))
                    temp_color = (*color[:3], alpha)
                    pygame.draw.circle(spell_surface, temp_color, center, i)
                
                self.images[f"spell_{spell_name}"] = spell_surface
                
    def _load_backgrounds(self):
        """加载背景图片"""
        bg_path = os.path.join(BACKGROUNDS_PATH, "arena.png")
        if os.path.exists(bg_path):
            self.images["background"] = load_image(bg_path, (SCREEN_WIDTH, SCREEN_HEIGHT))
        else:
            # 创建占位符背景
            bg_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            # 渐变背景
            for y in range(SCREEN_HEIGHT):
                color = (
                    int(50 + (y / SCREEN_HEIGHT) * 30),
                    int(80 + (y / SCREEN_HEIGHT) * 40),
                    int(100 + (y / SCREEN_HEIGHT) * 50)
                )
                pygame.draw.line(bg_surface, color, (0, y), (SCREEN_WIDTH, y))
            
            # 绘制地面
            ground_rect = pygame.Rect(0, SCREEN_HEIGHT - 100, SCREEN_WIDTH, 100)
            pygame.draw.rect(bg_surface, (80, 60, 40), ground_rect)
            pygame.draw.rect(bg_surface, (100, 80, 60), ground_rect, 3)
            
            self.images["background"] = bg_surface
            
    def get_image(self, key):
        """获取图片资源"""
        return self.images.get(key)
    
    def get_player_image(self):
        """获取玩家图像"""
        return self.images.get("player")
    
    def get_monster_image(self, monster_type, is_boss=False):
        """获取怪物图像"""
        prefix = "boss_" if is_boss else "monster_"
        return self.images.get(f"{prefix}{monster_type}")
    
    def get_element_icon(self, element):
        """获取元素图标"""
        return self.images.get(f"icon_{element}")
    
    def get_spell_image(self, spell_name):
        """获取法术特效图像"""
        return self.images.get(f"spell_{spell_name}")
    
    def get_background(self):
        """获取背景图像"""
        return self.images.get("background")

# 全局资源加载器实例
resource_loader = ResourceLoader()
