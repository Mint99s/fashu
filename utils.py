# 工具函数模块
# UTF-8编码

import pygame
import os
import math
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

def draw_text(surface, text, size, x, y, color=WHITE, font_name=None, center=False, shadow=True):
    """在表面上绘制文本（带阴影效果）"""
    try:
        if font_name:
            font = pygame.font.Font(font_name, size)
        else:
            chinese_fonts = [
                "simhei", "msyh", "simsun", "simkai", 
                "Microsoft YaHei", "SimHei", "SimSun",
                "NSimSun", "FangSong", "KaiTi", "MingLiU"
            ]
            font = None
            for font_family in chinese_fonts:
                try:
                    font = pygame.font.SysFont(font_family, size)
                    if font:
                        test_text = font.render("测试", True, (255, 255, 255))
                        if test_text.get_width() > 0:
                            break
                except:
                    continue
            
            if font is None:
                font = pygame.font.Font(None, size)
    except:
        font = pygame.font.Font(None, size)
    
    # 绘制阴影
    if shadow:
        shadow_surface = font.render(text, True, (0, 0, 0))
        shadow_rect = shadow_surface.get_rect()
        if center:
            shadow_rect.center = (x + 2, y + 2)
        else:
            shadow_rect.topleft = (x + 2, y + 2)
        surface.blit(shadow_surface, shadow_rect)
    
    # 绘制主文本
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    if center:
        text_rect.center = (x, y)
    else:
        text_rect.topleft = (x, y)
    surface.blit(text_surface, text_rect)
    return text_rect

def draw_rounded_rect(surface, rect, color, border_radius=5, border_width=0, border_color=None):
    """绘制圆角矩形"""
    x, y, width, height = rect
    
    # 创建带透明度的表面
    temp_surface = create_surface_with_transparency(width, height)
    
    # 绘制圆角矩形
    # 四个圆角
    pygame.draw.circle(temp_surface, color, (border_radius, border_radius), border_radius)
    pygame.draw.circle(temp_surface, color, (width - border_radius, border_radius), border_radius)
    pygame.draw.circle(temp_surface, color, (border_radius, height - border_radius), border_radius)
    pygame.draw.circle(temp_surface, color, (width - border_radius, height - border_radius), border_radius)
    
    # 中间矩形部分
    pygame.draw.rect(temp_surface, color, (border_radius, 0, width - 2 * border_radius, height))
    pygame.draw.rect(temp_surface, color, (0, border_radius, width, height - 2 * border_radius))
    
    # 绘制边框
    if border_width > 0 and border_color:
        pygame.draw.circle(temp_surface, border_color, (border_radius, border_radius), border_radius, border_width)
        pygame.draw.circle(temp_surface, border_color, (width - border_radius, border_radius), border_radius, border_width)
        pygame.draw.circle(temp_surface, border_color, (border_radius, height - border_radius), border_radius, border_width)
        pygame.draw.circle(temp_surface, border_color, (width - border_radius, height - border_radius), border_radius, border_width)
        pygame.draw.rect(temp_surface, border_color, (border_radius, 0, width - 2 * border_radius, border_width))
        pygame.draw.rect(temp_surface, border_color, (border_radius, height - border_width, width - 2 * border_radius, border_width))
        pygame.draw.rect(temp_surface, border_color, (0, border_radius, border_width, height - 2 * border_radius))
        pygame.draw.rect(temp_surface, border_color, (width - border_width, border_radius, border_width, height - 2 * border_radius))
    
    surface.blit(temp_surface, (x, y))

def draw_health_bar(surface, x, y, current_hp, max_hp, width=200, height=20, color=GREEN, background_color=DARK_GRAY):
    """绘制血条（带渐变和圆角效果）"""
    ratio = current_hp / max_hp
    
    # 绘制背景
    draw_rounded_rect(surface, (x, y, width, height), background_color, border_radius=height // 2)
    
    # 绘制血量部分
    fill_width = int(width * ratio)
    if fill_width > 0:
        # 创建渐变效果
        fill_surface = create_surface_with_transparency(fill_width, height)
        
        # 根据血量调整颜色
        if ratio > 0.6:
            bar_color = (50, 200, 50)  # 绿色
            highlight_color = (100, 255, 100)
        elif ratio > 0.3:
            bar_color = (200, 150, 0)  # 黄色
            highlight_color = (255, 200, 50)
        else:
            bar_color = (200, 50, 50)  # 红色
            highlight_color = (255, 100, 100)
        
        # 绘制渐变
        for i in range(height):
            alpha = int(200 - (i / height) * 100)
            line_color = (
                int(bar_color[0] + (highlight_color[0] - bar_color[0]) * (1 - i / height)),
                int(bar_color[1] + (highlight_color[1] - bar_color[1]) * (1 - i / height)),
                int(bar_color[2] + (highlight_color[2] - bar_color[2]) * (1 - i / height)),
                alpha
            )
            pygame.draw.line(fill_surface, line_color, (0, i), (fill_width, i))
        
        # 绘制圆角
        fill_rounded = create_surface_with_transparency(fill_width, height)
        draw_rounded_rect(fill_rounded, (0, 0, fill_width, height), (255, 255, 255, 255), border_radius=height // 2)
        
        # 使用遮罩
        fill_surface.blit(fill_rounded, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        
        surface.blit(fill_surface, (x, y))
    
    # 绘制边框
    draw_rounded_rect(surface, (x, y, width, height), (200, 200, 200), border_radius=height // 2, border_width=2, border_color=WHITE)

def draw_mana_bar(surface, x, y, current_mp, max_mp, width=200, height=15, color=BLUE, background_color=DARK_GRAY):
    """绘制法力条（带渐变和圆角效果）"""
    ratio = current_mp / max_mp
    
    # 绘制背景
    draw_rounded_rect(surface, (x, y, width, height), background_color, border_radius=height // 2)
    
    # 绘制法力部分
    fill_width = int(width * ratio)
    if fill_width > 0:
        fill_surface = create_surface_with_transparency(fill_width, height)
        
        # 蓝色渐变
        for i in range(height):
            alpha = int(200 - (i / height) * 100)
            brightness = 1 - (i / height) * 0.5
            line_color = (
                int(50 * brightness + 100),
                int(100 * brightness + 150),
                int(255 * brightness),
                alpha
            )
            pygame.draw.line(fill_surface, line_color, (0, i), (fill_width, i))
        
        # 绘制圆角
        fill_rounded = create_surface_with_transparency(fill_width, height)
        draw_rounded_rect(fill_rounded, (0, 0, fill_width, height), (255, 255, 255, 255), border_radius=height // 2)
        
        fill_surface.blit(fill_rounded, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        
        surface.blit(fill_surface, (x, y))
    
    # 绘制边框
    draw_rounded_rect(surface, (x, y, width, height), (200, 200, 255), border_radius=height // 2, border_width=2, border_color=(150, 200, 255))

def draw_panel(surface, x, y, width, height, title=None):
    """绘制UI面板（带阴影和边框）"""
    # 阴影
    shadow_offset = 3
    draw_rounded_rect(surface, (x + shadow_offset, y + shadow_offset, width, height), (0, 0, 0, 100), border_radius=8)
    
    # 主面板
    draw_rounded_rect(surface, (x, y, width, height), (40, 40, 60, 230), border_radius=8)
    
    # 边框
    draw_rounded_rect(surface, (x, y, width, height), (100, 100, 150, 255), border_radius=8, border_width=2, border_color=(150, 150, 200))
    
    # 标题
    if title:
        draw_text(surface, title, 16, x + 15, y + 12, WHITE)
        # 分隔线
        pygame.draw.line(surface, (80, 80, 120), (x + 10, y + 35), (x + width - 10, y + 35), 1)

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
