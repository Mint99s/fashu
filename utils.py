# 工具函数模块
# UTF-8编码

import pygame
import os
from config import *

def load_image(path, scale_size=None, colorkey=None):
    """加载图片并可选地缩放和设置透明色"""
    try:
        image = pygame.image.load(path).convert_alpha()
        if scale_size:
            image = pygame.transform.scale(image, scale_size)
        if colorkey is not None:
            if colorkey == -1:
                colorkey = image.get_at((0, 0))
            image.set_colorkey(colorkey, pygame.RLEACCEL)
        return image
    except pygame.error as e:
        print(f"无法加载图片: {path} - {e}")
        return create_placeholder_image(scale_size or (50, 50))

def create_placeholder_image(size, color=(100, 100, 100)):
    """创建占位符图片"""
    image = pygame.Surface(size, pygame.SRCALPHA)
    pygame.draw.rect(image, color, (0, 0, size[0], size[1]), 2)
    pygame.draw.line(image, color, (0, 0), (size[0], size[1]), 2)
    pygame.draw.line(image, color, (size[0], 0), (0, size[1]), 2)
    return image

def draw_text(surface, text, size, x, y, color=WHITE, font_name=None, center=False):
    """在表面上绘制文本"""
    font = pygame.font.Font(font_name, size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    if center:
        text_rect.center = (x, y)
    else:
        text_rect.topleft = (x, y)
    surface.blit(text_surface, text_rect)
    return text_rect

def draw_health_bar(surface, x, y, current_hp, max_hp, width=200, height=20, color=GREEN, background_color=DARK_GRAY):
    """绘制血条"""
    ratio = current_hp / max_hp
    pygame.draw.rect(surface, background_color, (x, y, width, height))
    pygame.draw.rect(surface, color, (x, y, width * ratio, height))
    pygame.draw.rect(surface, WHITE, (x, y, width, height), 2)

def draw_mana_bar(surface, x, y, current_mp, max_mp, width=200, height=15, color=BLUE, background_color=DARK_GRAY):
    """绘制法力条"""
    ratio = current_mp / max_mp
    pygame.draw.rect(surface, background_color, (x, y, width, height))
    pygame.draw.rect(surface, color, (x, y, width * ratio, height))
    pygame.draw.rect(surface, WHITE, (x, y, width, height), 2)

def draw_cooldown_indicator(surface, x, y, cooldown_remaining, cooldown_total, size=40):
    """绘制冷却指示器"""
    if cooldown_remaining <= 0:
        return
    
    ratio = cooldown_remaining / cooldown_total
    arc_rect = pygame.Rect(x, y, size, size)
    
    # 背景圆
    pygame.draw.circle(surface, (50, 50, 50, 150), (x + size // 2, y + size // 2), size // 2)
    
    # 冷却扇形
    start_angle = -90  # 从顶部开始
    end_angle = int(start_angle + (360 * (1 - ratio)))
    pygame.draw.arc(surface, (200, 200, 200, 200), arc_rect, 
                    start_angle * 3.14159 / 180, end_angle * 3.14159 / 180, 3)

def get_distance(point1, point2):
    """计算两点之间的距离"""
    dx = point1[0] - point2[0]
    dy = point1[1] - point2[1]
    return (dx ** 2 + dy ** 2) ** 0.5

def normalize_vector(dx, dy):
    """归一化向量"""
    length = (dx ** 2 + dy ** 2) ** 0.5
    if length > 0:
        return dx / length, dy / length
    return 0, 0

def check_collision_circle(center1, radius1, center2, radius2):
    """检查两个圆形碰撞"""
    distance = get_distance(center1, center2)
    return distance < (radius1 + radius2)

def check_collision_rect(rect1, rect2):
    """检查两个矩形碰撞"""
    return rect1.colliderect(rect2)

def create_surface_with_transparency(width, height):
    """创建带透明度的表面"""
    return pygame.Surface((width, height), pygame.SRCALPHA)

def fade_surface(surface, alpha):
    """淡入淡出表面"""
    surface_copy = surface.copy()
    surface_copy.fill((255, 255, 255, alpha), special_flags=pygame.BLEND_RGBA_MULT)
    return surface_copy
