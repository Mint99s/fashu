# 素材生成脚本
# UTF-8编码
# 用于生成游戏所需的PNG图像素材

import pygame
import os
from config import *

# 初始化Pygame
pygame.init()

# 创建一个临时表面用于绘制
temp_surface = pygame.Surface((100, 100), pygame.SRCALPHA)

def create_mage_image(size=PLAYER_SIZE):
    """创建法师角色图像"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 法师身体
    body_color = (100, 50, 150)
    robe_color = (80, 30, 120)
    
    # 法袍
    pygame.draw.ellipse(surface, robe_color, (size//4, size//3, size//2, size//2))
    
    # 头部
    skin_color = (220, 180, 150)
    pygame.draw.circle(surface, skin_color, (size//2, size//4), size//6)
    
    # 法师帽
    hat_color = (70, 20, 100)
    pygame.draw.polygon(surface, hat_color, [
        (size//2, 5),
        (size//3, size//4),
        (2*size//3, size//4)
    ])
    
    # 帽子边缘
    pygame.draw.ellipse(surface, hat_color, (size//4, size//4 - 5, size//2, size//10))
    
    # 眼睛
    pygame.draw.circle(surface, (255, 255, 255), (size//2 - 5, size//4), 3)
    pygame.draw.circle(surface, (255, 255, 255), (size//2 + 5, size//4), 3)
    pygame.draw.circle(surface, (30, 30, 30), (size//2 - 5, size//4), 2)
    pygame.draw.circle(surface, (30, 30, 30), (size//2 + 5, size//4), 2)
    
    # 法杖
    staff_color = (120, 80, 40)
    pygame.draw.rect(surface, staff_color, (3*size//4 - 3, size//4, 6, size//2))
    pygame.draw.circle(surface, (255, 200, 100), (3*size//4, size//6), 8)
    pygame.draw.circle(surface, (255, 255, 200), (3*size//4, size//6), 4)
    
    return surface

def create_slime_image(size):
    """创建史莱姆怪物图像"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    color = MONSTER_TYPES["slime"]["color"]
    
    # 史莱姆身体
    pygame.draw.ellipse(surface, color, (5, size//4, size-10, size//2))
    pygame.draw.ellipse(surface, (50, 255, 150), (8, size//4 + 5, size-16, size//3))
    
    # 眼睛
    pygame.draw.circle(surface, (255, 255, 255), (size//3, size//2), 5)
    pygame.draw.circle(surface, (255, 255, 255), (2*size//3, size//2), 5)
    pygame.draw.circle(surface, (0, 0, 0), (size//3, size//2), 3)
    pygame.draw.circle(surface, (0, 0, 0), (2*size//3, size//2), 3)
    
    return surface

def create_goblin_image(size):
    """创建哥布林怪物图像"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    color = MONSTER_TYPES["goblin"]["color"]
    
    # 身体
    pygame.draw.rect(surface, color, (size//4, size//3, size//2, size//2))
    
    # 头部
    pygame.draw.circle(surface, (180, 130, 80), (size//2, size//4), size//5)
    
    # 耳朵
    pygame.draw.polygon(surface, (180, 130, 80), [
        (size//3, size//5),
        (size//5, size//10),
        (size//3, size//3)
    ])
    pygame.draw.polygon(surface, (180, 130, 80), [
        (2*size//3, size//5),
        (4*size//5, size//10),
        (2*size//3, size//3)
    ])
    
    # 眼睛
    pygame.draw.circle(surface, (255, 200, 0), (size//3, size//4), 4)
    pygame.draw.circle(surface, (255, 200, 0), (2*size//3, size//4), 4)
    pygame.draw.circle(surface, (0, 0, 0), (size//3, size//4), 2)
    pygame.draw.circle(surface, (0, 0, 0), (2*size//3, size//4), 2)
    
    return surface

def create_skeleton_image(size):
    """创建骷髅怪物图像"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    color = MONSTER_TYPES["skeleton"]["color"]
    
    # 身体骨架
    pygame.draw.rect(surface, color, (size//3, size//3, size//3, size//2))
    
    # 头骨
    pygame.draw.circle(surface, color, (size//2, size//4), size//5)
    
    # 眼眶
    pygame.draw.circle(surface, (50, 50, 50), (size//3, size//4), 5)
    pygame.draw.circle(surface, (50, 50, 50), (2*size//3, size//4), 5)
    
    # 发光的眼睛
    pygame.draw.circle(surface, (150, 200, 255), (size//3, size//4), 3)
    pygame.draw.circle(surface, (150, 200, 255), (2*size//3, size//4), 3)
    
    # 鼻子
    pygame.draw.polygon(surface, (100, 100, 100), [
        (size//2, size//4),
        (size//2 - 3, size//4 + 5),
        (size//2 + 3, size//4 + 5)
    ])
    
    return surface

def create_orc_image(size):
    """创建兽人怪物图像"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    color = MONSTER_TYPES["orc"]["color"]
    
    # 强壮的身体
    pygame.draw.rect(surface, color, (size//5, size//3, 3*size//5, size//2))
    pygame.draw.rect(surface, (80, 130, 80), (size//5 - 5, size//3, size//5, size//3))
    pygame.draw.rect(surface, (80, 130, 80), (3*size//5, size//3, size//5, size//3))
    
    # 头部
    pygame.draw.circle(surface, (100, 150, 100), (size//2, size//4), size//5)
    
    # 眼睛
    pygame.draw.circle(surface, (255, 100, 100), (size//3, size//4), 5)
    pygame.draw.circle(surface, (255, 100, 100), (2*size//3, size//4), 5)
    pygame.draw.circle(surface, (0, 0, 0), (size//3, size//4), 2)
    pygame.draw.circle(surface, (0, 0, 0), (2*size//3, size//4), 2)
    
    # 獠牙
    pygame.draw.rect(surface, (255, 255, 255), (size//3 - 2, size//4 + 8, 4, 8))
    pygame.draw.rect(surface, (255, 255, 255), (2*size//3 - 2, size//4 + 8, 4, 8))
    
    return surface

def create_dragon_image(size):
    """创建龙Boss图像"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    color = BOSS_TYPES["dragon"]["color"]
    
    # 身体
    pygame.draw.ellipse(surface, color, (size//6, size//3, 2*size//3, size//2))
    
    # 头部
    pygame.draw.ellipse(surface, (180, 40, 40), (2*size//3, size//6, size//4, size//5))
    
    # 角
    pygame.draw.polygon(surface, (255, 200, 100), [
        (2*size//3 + 10, size//6),
        (2*size//3, size//12),
        (2*size//3 + 20, size//8)
    ])
    pygame.draw.polygon(surface, (255, 200, 100), [
        (2*size//3 + 10, size//6 + 20),
        (2*size//3 + 5, size//8),
        (2*size//3 + 25, size//6 + 10)
    ])
    
    # 翅膀
    pygame.draw.polygon(surface, (150, 30, 30), [
        (size//6, size//3),
        (size//10, size//6),
        (size//4, size//3)
    ])
    pygame.draw.polygon(surface, (150, 30, 30), [
        (2*size//3, size//3),
        (9*size//10, size//6),
        (3*size//4, size//3)
    ])
    
    # 眼睛
    pygame.draw.circle(surface, (255, 200, 0), (2*size//3 + 15, size//5), 8)
    pygame.draw.circle(surface, (0, 0, 0), (2*size//3 + 15, size//5), 4)
    
    # 尾巴
    pygame.draw.polygon(surface, (180, 40, 40), [
        (size//6, 2*size//3),
        (size//12, 3*size//4),
        (size//6, 5*size//6)
    ])
    
    return surface

def create_lich_image(size):
    """创建巫妖Boss图像"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    color = BOSS_TYPES["lich"]["color"]
    
    # 法袍
    pygame.draw.ellipse(surface, color, (size//5, size//3, 3*size//5, size//2))
    
    # 头部（骷髅）
    pygame.draw.circle(surface, (200, 200, 200), (size//2, size//4), size//5)
    
    # 法师帽
    pygame.draw.polygon(surface, (80, 40, 120), [
        (size//2, 10),
        (size//3, size//4),
        (2*size//3, size//4)
    ])
    pygame.draw.ellipse(surface, (80, 40, 120), (size//4, size//4 - 5, size//2, size//10))
    
    # 发光的眼睛
    pygame.draw.circle(surface, (100, 50, 200), (size//3, size//4), 6)
    pygame.draw.circle(surface, (100, 50, 200), (2*size//3, size//4), 6)
    pygame.draw.circle(surface, (200, 150, 255), (size//3, size//4), 3)
    pygame.draw.circle(surface, (200, 150, 255), (2*size//3, size//4), 3)
    
    # 法杖
    pygame.draw.rect(surface, (100, 80, 120), (3*size//4 - 4, size//4, 8, size//2))
    pygame.draw.circle(surface, (150, 100, 255), (3*size//4, size//6), 10)
    pygame.draw.circle(surface, (200, 150, 255), (3*size//4, size//6), 5)
    
    return surface

def create_demon_image(size):
    """创建恶魔Boss图像"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    color = BOSS_TYPES["demon"]["color"]
    
    # 身体
    pygame.draw.ellipse(surface, color, (size//5, size//3, 3*size//5, size//2))
    
    # 头部
    pygame.draw.circle(surface, (150, 0, 0), (size//2, size//4), size//5)
    
    # 角
    pygame.draw.polygon(surface, (255, 100, 50), [
        (size//3, size//5),
        (size//4, size//12),
        (size//3, size//4)
    ])
    pygame.draw.polygon(surface, (255, 100, 50), [
        (2*size//3, size//5),
        (3*size//4, size//12),
        (2*size//3, size//4)
    ])
    
    # 眼睛
    pygame.draw.circle(surface, (255, 50, 50), (size//3, size//4), 7)
    pygame.draw.circle(surface, (255, 50, 50), (2*size//3, size//4), 7)
    pygame.draw.circle(surface, (0, 0, 0), (size//3, size//4), 4)
    pygame.draw.circle(surface, (0, 0, 0), (2*size//3, size//4), 4)
    
    # 牙齿
    pygame.draw.rect(surface, (255, 255, 255), (size//3 - 3, size//4 + 10, 6, 12))
    pygame.draw.rect(surface, (255, 255, 255), (2*size//3 - 3, size//4 + 10, 6, 12))
    
    # 尾巴
    pygame.draw.polygon(surface, (180, 0, 0), [
        (size//5, 3*size//4),
        (size//10, 5*size//6),
        (size//6, 3*size//4 + 10)
    ])
    
    return surface

def create_element_icon(element, size=50):
    """创建元素图标"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    if element == ELEMENT_FIRE:
        # 火焰图标
        colors = [(255, 100, 0), (255, 150, 0), (255, 200, 0)]
        pygame.draw.polygon(surface, colors[0], [
            (size//2, 5),
            (size//5, size-10),
            (size//2, size-20),
            (4*size//5, size-10)
        ])
        pygame.draw.polygon(surface, colors[1], [
            (size//2, 15),
            (size//4, size-15),
            (size//2, size-25),
            (3*size//4, size-15)
        ])
        pygame.draw.polygon(surface, (255, 255, 200), [
            (size//2, 25),
            (size//3, size-20),
            (size//2, size-30),
            (2*size//3, size-20)
        ])
        
    elif element == ELEMENT_ICE:
        # 冰图标
        colors = [(0, 200, 255), (100, 220, 255), (200, 240, 255)]
        
        # 六边形
        pygame.draw.polygon(surface, colors[0], [
            (size//2, 5),
            (size//5, size//3),
            (size//5, 2*size//3),
            (size//2, size-5),
            (4*size//5, 2*size//3),
            (4*size//5, size//3)
        ])
        pygame.draw.polygon(surface, colors[1], [
            (size//2, 12),
            (size//4, size//3),
            (size//4, 2*size//3),
            (size//2, size-12),
            (3*size//4, 2*size//3),
            (3*size//4, size//3)
        ])
        pygame.draw.polygon(surface, colors[2], [
            (size//2, 20),
            (size//3, size//3),
            (size//3, 2*size//3),
            (size//2, size-20),
            (2*size//3, 2*size//3),
            (2*size//3, size//3)
        ])
        
    elif element == ELEMENT_THUNDER:
        # 雷图标
        colors = [(255, 255, 0), (255, 255, 100), (255, 255, 200)]
        pygame.draw.polygon(surface, colors[0], [
            (size//2 + 5, 5),
            (size//3, size//2),
            (size//2, size//2),
            (size//2 - 5, size-5),
            (2*size//3, size//2),
            (size//2, size//2)
        ])
        pygame.draw.polygon(surface, colors[1], [
            (size//2 + 5, 10),
            (size//3 + 5, size//2),
            (size//2 + 2, size//2),
            (size//2 - 5, size-10),
            (2*size//3 - 5, size//2),
            (size//2 - 2, size//2)
        ])
    
    return surface

def create_spell_effect(spell_type, size):
    """创建法术特效"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size // 2, size // 2)
    
    # 基础渐变效果
    if spell_type == "fireball":
        colors = [(255, 100, 0), (255, 150, 0), (255, 200, 0), (255, 255, 200)]
    elif spell_type == "ice_arrow":
        colors = [(0, 200, 255), (100, 220, 255), (200, 240, 255)]
    elif spell_type == "thunder":
        colors = [(255, 255, 0), (255, 255, 100), (255, 255, 200)]
    elif spell_type == "steam":
        colors = [(200, 200, 255), (220, 220, 255), (240, 240, 255)]
    elif spell_type == "fire_thunder":
        colors = [(255, 50, 0), (255, 100, 0), (255, 150, 0), (255, 255, 0)]
    elif spell_type == "ice_thunder":
        colors = [(50, 150, 255), (100, 200, 255), (150, 220, 255)]
    elif spell_type == "element_storm":
        colors = [(150, 0, 255), (200, 50, 255), (255, 100, 255), (255, 200, 255)]
    else:
        colors = [(100, 100, 100), (150, 150, 150), (200, 200, 200)]
    
    # 绘制多层同心圆效果
    radius_step = size // (len(colors) * 2)
    for i, color in enumerate(reversed(colors)):
        radius = size // 2 - i * radius_step
        if radius > 0:
            pygame.draw.circle(surface, (*color[:3], 100 + i * 30), center, radius)
    
    # 中心亮点
    pygame.draw.circle(surface, (255, 255, 255), center, size // 8)
    
    return surface

def create_background(size_width=SCREEN_WIDTH, size_height=SCREEN_HEIGHT):
    """创建地图背景"""
    surface = pygame.Surface((size_width, size_height))
    
    # 天空渐变
    for y in range(size_height - 150):
        color = (
            int(50 + (y / (size_height - 150)) * 80),
            int(80 + (y / (size_height - 150)) * 100),
            int(120 + (y / (size_height - 150)) * 80)
        )
        pygame.draw.line(surface, color, (0, y), (size_width, y))
    
    # 远景山脉
    mountain_color = (60, 80, 100)
    pygame.draw.polygon(surface, mountain_color, [
        (0, size_height - 200),
        (size_width // 4, size_height - 350),
        (size_width // 2, size_height - 280),
        (3*size_width // 4, size_height - 320),
        (size_width, size_height - 200),
        (size_width, size_height - 150),
        (0, size_height - 150)
    ])
    
    # 地面
    ground_color = (80, 60, 40)
    ground_rect = pygame.Rect(0, size_height - 150, size_width, 150)
    pygame.draw.rect(surface, ground_color, ground_rect)
    
    # 地面纹理
    for x in range(0, size_width, 40):
        for y in range(size_height - 150, size_height, 30):
            pygame.draw.rect(surface, (90, 70, 50), (x, y, 35, 25), 1)
    
    # 地面边框
    pygame.draw.rect(surface, (120, 100, 80), ground_rect, 4)
    
    # 一些装饰性的石块
    stone_positions = [
        (100, size_height - 140, 30),
        (size_width - 150, size_height - 135, 35),
        (size_width // 2 - 200, size_height - 145, 25),
        (size_width // 2 + 200, size_height - 142, 28)
    ]
    for x, y, size in stone_positions:
        pygame.draw.ellipse(surface, (100, 100, 100), (x, y, size, size * 2 // 3))
        pygame.draw.ellipse(surface, (120, 120, 120), (x + 2, y + 2, size - 4, size * 2 // 3 - 4))
    
    return surface

def save_image(surface, path):
    """保存图像到文件"""
    pygame.image.save(surface, path)
    print(f"已保存: {path}")

def main():
    """主函数：生成所有游戏素材"""
    print("开始生成游戏素材...")
    
    # 确保目录存在
    os.makedirs(CHARACTERS_PATH, exist_ok=True)
    os.makedirs(MONSTERS_PATH, exist_ok=True)
    os.makedirs(ELEMENTS_PATH, exist_ok=True)
    os.makedirs(SPELLS_PATH, exist_ok=True)
    os.makedirs(BACKGROUNDS_PATH, exist_ok=True)
    
    # 生成玩家角色
    print("\n生成玩家角色...")
    mage_image = create_mage_image()
    save_image(mage_image, os.path.join(CHARACTERS_PATH, "mage.png"))
    
    # 生成普通怪物
    print("\n生成普通怪物...")
    save_image(create_slime_image(MONSTER_TYPES["slime"]["size"]), 
               os.path.join(MONSTERS_PATH, "slime.png"))
    save_image(create_goblin_image(MONSTER_TYPES["goblin"]["size"]), 
               os.path.join(MONSTERS_PATH, "goblin.png"))
    save_image(create_skeleton_image(MONSTER_TYPES["skeleton"]["size"]), 
               os.path.join(MONSTERS_PATH, "skeleton.png"))
    save_image(create_orc_image(MONSTER_TYPES["orc"]["size"]), 
               os.path.join(MONSTERS_PATH, "orc.png"))
    
    # 生成Boss怪物
    print("\n生成Boss怪物...")
    save_image(create_dragon_image(BOSS_TYPES["dragon"]["size"]), 
               os.path.join(MONSTERS_PATH, "dragon.png"))
    save_image(create_lich_image(BOSS_TYPES["lich"]["size"]), 
               os.path.join(MONSTERS_PATH, "lich.png"))
    save_image(create_demon_image(BOSS_TYPES["demon"]["size"]), 
               os.path.join(MONSTERS_PATH, "demon.png"))
    
    # 生成元素图标
    print("\n生成元素图标...")
    save_image(create_element_icon(ELEMENT_FIRE), 
               os.path.join(ELEMENTS_PATH, "fire.png"))
    save_image(create_element_icon(ELEMENT_ICE), 
               os.path.join(ELEMENTS_PATH, "ice.png"))
    save_image(create_element_icon(ELEMENT_THUNDER), 
               os.path.join(ELEMENTS_PATH, "thunder.png"))
    
    # 生成法术特效
    print("\n生成法术特效...")
    spell_configs = {
        "fireball": 30,
        "ice_arrow": 25,
        "thunder": 35,
        "steam": 40,
        "fire_thunder": 45,
        "ice_thunder": 42,
        "element_storm": 60
    }
    for spell_name, size in spell_configs.items():
        save_image(create_spell_effect(spell_name, size), 
                   os.path.join(SPELLS_PATH, f"{spell_name}.png"))
    
    # 生成背景
    print("\n生成地图背景...")
    save_image(create_background(), 
               os.path.join(BACKGROUNDS_PATH, "arena.png"))
    
    print("\n所有素材生成完成！")

if __name__ == "__main__":
    main()
    pygame.quit()
