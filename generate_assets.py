# 素材生成脚本 - 优化版
# UTF-8编码
# 用于生成游戏所需的PNG图像素材（改进画风）

import pygame
import os
import math
from config import *

# 初始化Pygame
pygame.init()

def draw_gradient_circle(surface, center, radius, color, highlight_color=None, alpha=255):
    """绘制渐变圆形"""
    x, y = center
    for i in range(radius, 0, -1):
        ratio = i / radius
        if highlight_color:
            r = int(color[0] * ratio + highlight_color[0] * (1 - ratio))
            g = int(color[1] * ratio + highlight_color[1] * (1 - ratio))
            b = int(color[2] * ratio + highlight_color[2] * (1 - ratio))
        else:
            brightness = int(150 + 100 * ratio)
            r = min(255, int(color[0] * brightness / 200))
            g = min(255, int(color[1] * brightness / 200))
            b = min(255, int(color[2] * brightness / 200))
        
        current_alpha = int(alpha * ratio)
        pygame.draw.circle(surface, (r, g, b, current_alpha), (int(x), int(y)), i)

def draw_gradient_ellipse(surface, rect, color, highlight_color=None, alpha=255):
    """绘制渐变椭圆"""
    x, y, w, h = rect
    cx, cy = x + w // 2, y + h // 2
    rx, ry = w // 2, h // 2
    
    for i in range(min(rx, ry), 0, -1):
        ratio = i / min(rx, ry)
        if highlight_color:
            r = int(color[0] * ratio + highlight_color[0] * (1 - ratio))
            g = int(color[1] * ratio + highlight_color[1] * (1 - ratio))
            b = int(color[2] * ratio + highlight_color[2] * (1 - ratio))
        else:
            brightness = int(150 + 100 * ratio)
            r = min(255, int(color[0] * brightness / 200))
            g = min(255, int(color[1] * brightness / 200))
            b = min(255, int(color[2] * brightness / 200))
        
        current_alpha = int(alpha * ratio)
        current_rx = int(rx * ratio)
        current_ry = int(ry * ratio)
        
        ellipse_rect = (cx - current_rx, cy - current_ry, current_rx * 2, current_ry * 2)
        pygame.draw.ellipse(surface, (r, g, b, current_alpha), ellipse_rect)

def draw_shadow(surface, rect, shadow_offset=5, alpha=100):
    """绘制阴影"""
    x, y, w, h = rect
    shadow_rect = (x + shadow_offset, y + shadow_offset, w, h)
    
    # 创建阴影表面
    shadow_surface = pygame.Surface((w, h), pygame.SRCALPHA)
    pygame.draw.ellipse(shadow_surface, (0, 0, 0, alpha), (0, 0, w, h))
    
    # 缩放阴影使其稍大
    shadow_surface = pygame.transform.scale(shadow_surface, (w + 10, h + 5))
    surface.blit(shadow_surface, (x + shadow_offset - 5, y + shadow_offset))

def create_mage_image(size=PLAYER_SIZE):
    """创建法师角色图像（改进版）"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 颜色定义
    robe_main = (70, 30, 120)
    robe_dark = (50, 20, 90)
    robe_light = (100, 60, 160)
    skin_color = (220, 180, 150)
    skin_dark = (180, 140, 120)
    hat_color = (60, 20, 100)
    hat_dark = (40, 10, 70)
    staff_color = (100, 70, 30)
    staff_gem = (255, 200, 100)
    
    # 阴影
    draw_shadow(surface, (size//4 - 5, size//3 - 5, size//2 + 10, size//2 + 10), shadow_offset=3)
    
    # 法袍 - 渐变效果
    robe_rect = (size//4, size//3, size//2, size//2)
    draw_gradient_ellipse(surface, robe_rect, robe_dark, robe_light)
    
    # 法袍装饰
    pygame.draw.ellipse(surface, robe_light, (size//4 + 5, size//3 + 5, size//2 - 10, size//3), 2)
    
    # 腰带
    belt_y = size//3 + size//4
    pygame.draw.rect(surface, (150, 100, 50), (size//4, belt_y, size//2, 6))
    pygame.draw.rect(surface, (200, 150, 80), (size//2 - 8, belt_y - 2, 16, 10))
    
    # 头部 - 渐变效果
    head_center = (size//2, size//4)
    head_radius = size//6
    draw_gradient_circle(surface, head_center, head_radius, skin_dark, skin_color)
    
    # 法师帽
    hat_points = [
        (size//2, 3),
        (size//3 - 5, size//4 - 5),
        (2*size//3 + 5, size//4 - 5)
    ]
    
    # 绘制帽子主体
    pygame.draw.polygon(surface, hat_dark, hat_points)
    pygame.draw.polygon(surface, hat_color, [
        (size//2, 8),
        (size//3, size//4 - 2),
        (2*size//3, size//4 - 2)
    ])
    
    # 帽子边缘（宽边）
    brim_rect = (size//4 - 5, size//4 - 8, size//2 + 10, size//10 + 5)
    pygame.draw.ellipse(surface, hat_dark, brim_rect)
    pygame.draw.ellipse(surface, hat_color, (size//4, size//4 - 5, size//2, size//10))
    
    # 帽子装饰带
    pygame.draw.rect(surface, (150, 100, 50), (size//4, size//4 - 3, size//2, 4))
    
    # 眼睛 - 更有神的眼睛
    eye_y = size//4 - 2
    eye_radius = 4
    
    # 左眼
    pygame.draw.circle(surface, (255, 255, 255), (size//2 - 7, eye_y), eye_radius)
    pygame.draw.circle(surface, (30, 50, 80), (size//2 - 7, eye_y), 2)
    pygame.draw.circle(surface, (255, 255, 255), (size//2 - 8, eye_y - 1), 1)
    
    # 右眼
    pygame.draw.circle(surface, (255, 255, 255), (size//2 + 7, eye_y), eye_radius)
    pygame.draw.circle(surface, (30, 50, 80), (size//2 + 7, eye_y), 2)
    pygame.draw.circle(surface, (255, 255, 255), (size//2 + 6, eye_y - 1), 1)
    
    # 眉毛
    pygame.draw.arc(surface, (50, 30, 20), (size//2 - 15, eye_y - 10, 12, 8), 0, 3.14, 1)
    pygame.draw.arc(surface, (50, 30, 20), (size//2 + 3, eye_y - 10, 12, 8), 0, 3.14, 1)
    
    # 法杖
    staff_x = 3*size//4 - 2
    staff_top_y = size//8
    
    # 法杖杆
    pygame.draw.rect(surface, staff_color, (staff_x, size//6, 6, size//2 + 5))
    pygame.draw.rect(surface, (130, 90, 50), (staff_x + 1, size//6, 2, size//2 + 5))
    
    # 法杖顶部宝石
    gem_center = (staff_x + 3, staff_top_y + 5)
    draw_gradient_circle(surface, gem_center, 10, (200, 150, 50), (255, 255, 150))
    
    # 宝石光晕
    halo_surface = pygame.Surface((30, 30), pygame.SRCALPHA)
    for i in range(15, 5, -1):
        alpha = int(100 * (1 - (i - 5) / 10))
        pygame.draw.circle(halo_surface, (255, 220, 100, alpha), (15, 15), i)
    surface.blit(halo_surface, (gem_center[0] - 15, gem_center[1] - 15))
    
    # 手部（简化）
    hand_y = size//3 + size//5
    pygame.draw.ellipse(surface, skin_color, (3*size//4 - 10, hand_y, 12, 10))
    
    return surface

def create_slime_image(size):
    """创建史莱姆怪物图像（改进版）"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 颜色定义
    slime_main = (50, 200, 100)
    slime_dark = (30, 150, 70)
    slime_light = (100, 255, 150)
    slime_highlight = (180, 255, 200)
    
    # 阴影
    draw_shadow(surface, (5, size//4, size-10, size//2), shadow_offset=2)
    
    # 史莱姆身体 - 果冻质感
    body_rect = (8, size//4 + 2, size-16, size//2 - 4)
    draw_gradient_ellipse(surface, body_rect, slime_dark, slime_light)
    
    # 高光效果（顶部反光）
    highlight_rect = (size//4, size//4 + 8, size//2, size//6)
    highlight_surface = pygame.Surface((size//2, size//6), pygame.SRCALPHA)
    pygame.draw.ellipse(highlight_surface, slime_highlight + (100,), (0, 0, size//2, size//6))
    surface.blit(highlight_surface, (size//4, size//4 + 8))
    
    # 眼睛 - 可爱的大眼睛
    eye_y = size//2 - 5
    eye_spacing = size//4
    
    # 左眼
    pygame.draw.ellipse(surface, (255, 255, 255), (eye_spacing - 6, eye_y - 8, 14, 16))
    pygame.draw.ellipse(surface, (30, 30, 50), (eye_spacing - 3, eye_y - 3, 8, 10))
    pygame.draw.circle(surface, (255, 255, 255), (eye_spacing - 1, eye_y - 1), 2)
    
    # 右眼
    pygame.draw.ellipse(surface, (255, 255, 255), (size - eye_spacing - 8, eye_y - 8, 14, 16))
    pygame.draw.ellipse(surface, (30, 30, 50), (size - eye_spacing - 5, eye_y - 3, 8, 10))
    pygame.draw.circle(surface, (255, 255, 255), (size - eye_spacing - 3, eye_y - 1), 2)
    
    # 嘴巴
    mouth_y = eye_y + 12
    pygame.draw.arc(surface, (20, 80, 40), (size//2 - 10, mouth_y, 20, 12), 3.14, 0, 2)
    
    return surface

def create_goblin_image(size):
    """创建哥布林怪物图像（改进版）"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 颜色定义
    skin_main = (120, 160, 60)
    skin_dark = (80, 120, 40)
    skin_light = (150, 180, 90)
    eye_color = (255, 200, 0)
    eye_dark = (200, 150, 0)
    cloth_color = (100, 70, 40)
    cloth_dark = (70, 50, 30)
    
    # 阴影
    draw_shadow(surface, (size//5, size//3, 3*size//5, size//2), shadow_offset=2)
    
    # 身体
    body_rect = (size//4, size//3, size//2, size//2)
    draw_gradient_ellipse(surface, body_rect, cloth_dark, cloth_color)
    
    # 衣服装饰
    pygame.draw.rect(surface, (150, 100, 50), (size//2 - 5, size//3, 10, size//3))
    
    # 头部
    head_center = (size//2, size//4)
    head_radius = size//5
    draw_gradient_circle(surface, head_center, head_radius, skin_dark, skin_light)
    
    # 耳朵
    ear_points_left = [
        (size//3 - 2, size//5),
        (size//5 - 5, size//12),
        (size//3, size//4)
    ]
    pygame.draw.polygon(surface, skin_dark, ear_points_left)
    pygame.draw.polygon(surface, skin_main, [
        (size//3, size//5 + 2),
        (size//5, size//12 + 2),
        (size//3 + 2, size//4)
    ])
    
    ear_points_right = [
        (2*size//3 + 2, size//5),
        (4*size//5 + 5, size//12),
        (2*size//3, size//4)
    ]
    pygame.draw.polygon(surface, skin_dark, ear_points_right)
    pygame.draw.polygon(surface, skin_main, [
        (2*size//3, size//5 + 2),
        (4*size//5, size//12 + 2),
        (2*size//3 - 2, size//4)
    ])
    
    # 眼睛
    eye_y = size//4
    eye_radius = 5
    
    # 左眼
    pygame.draw.circle(surface, (255, 255, 200), (size//3 - 2, eye_y), eye_radius + 1)
    pygame.draw.circle(surface, eye_color, (size//3 - 2, eye_y), eye_radius)
    pygame.draw.circle(surface, (50, 30, 0), (size//3 - 2, eye_y), 2)
    
    # 右眼
    pygame.draw.circle(surface, (255, 255, 200), (2*size//3 + 2, eye_y), eye_radius + 1)
    pygame.draw.circle(surface, eye_color, (2*size//3 + 2, eye_y), eye_radius)
    pygame.draw.circle(surface, (50, 30, 0), (2*size//3 + 2, eye_y), 2)
    
    # 眉毛（愤怒的眉毛）
    pygame.draw.line(surface, (50, 80, 20), (size//3 - 8, eye_y - 8), (size//3 + 3, eye_y - 5), 2)
    pygame.draw.line(surface, (50, 80, 20), (2*size//3 + 8, eye_y - 8), (2*size//3 - 3, eye_y - 5), 2)
    
    # 鼻子
    pygame.draw.ellipse(surface, skin_dark, (size//2 - 4, eye_y + 3, 8, 6))
    
    # 嘴巴（尖牙）
    mouth_y = eye_y + 10
    pygame.draw.rect(surface, (30, 20, 10), (size//2 - 8, mouth_y, 16, 6))
    
    # 牙齿
    pygame.draw.rect(surface, (255, 255, 240), (size//2 - 6, mouth_y, 4, 8))
    pygame.draw.rect(surface, (255, 255, 240), (size//2 + 2, mouth_y, 4, 8))
    
    return surface

def create_skeleton_image(size):
    """创建骷髅怪物图像（改进版）"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 颜色定义
    bone_main = (220, 220, 210)
    bone_dark = (180, 180, 160)
    bone_light = (240, 240, 230)
    eye_glow = (100, 200, 255)
    eye_glow_bright = (150, 230, 255)
    
    # 阴影
    draw_shadow(surface, (size//3, size//3, size//3, size//2), shadow_offset=2)
    
    # 身体骨架
    spine_x = size//2
    spine_top = size//3
    spine_bottom = 3*size//4
    
    # 脊柱
    for i in range(4):
        y = spine_top + i * (size//6)
        pygame.draw.ellipse(surface, bone_dark, (spine_x - 6, y, 12, 8))
        pygame.draw.ellipse(surface, bone_main, (spine_x - 5, y + 1, 10, 6))
    
    # 肋骨
    for i in range(3):
        y = spine_top + 5 + i * (size//8)
        pygame.draw.arc(surface, bone_dark, (spine_x - 15, y, 30, 15), 0, 3.14, 2)
        pygame.draw.arc(surface, bone_main, (spine_x - 14, y + 1, 28, 13), 0, 3.14, 1)
    
    # 头骨
    head_center = (size//2, size//4)
    head_radius = size//5
    
    # 头骨主体
    draw_gradient_circle(surface, head_center, head_radius, bone_dark, bone_light)
    
    # 下颌
    jaw_points = [
        (size//2 - head_radius + 5, size//4 + 5),
        (size//2, size//4 + head_radius - 3),
        (size//2 + head_radius - 5, size//4 + 5)
    ]
    pygame.draw.polygon(surface, bone_dark, jaw_points)
    
    # 眼眶
    eye_socket_radius = 6
    
    # 左眼窝
    pygame.draw.circle(surface, (40, 40, 50), (size//3, size//4), eye_socket_radius + 1)
    pygame.draw.circle(surface, (20, 20, 30), (size//3, size//4), eye_socket_radius)
    
    # 右眼窝
    pygame.draw.circle(surface, (40, 40, 50), (2*size//3, size//4), eye_socket_radius + 1)
    pygame.draw.circle(surface, (20, 20, 30), (2*size//3, size//4), eye_socket_radius)
    
    # 发光眼睛
    glow_radius = 4
    
    # 左眼光晕
    for i in range(glow_radius, 0, -1):
        alpha = int(150 * (i / glow_radius))
        pygame.draw.circle(surface, (*eye_glow, alpha), (size//3, size//4), i)
    pygame.draw.circle(surface, eye_glow_bright, (size//3, size//4), 2)
    
    # 右眼光晕
    for i in range(glow_radius, 0, -1):
        alpha = int(150 * (i / glow_radius))
        pygame.draw.circle(surface, (*eye_glow, alpha), (2*size//3, size//4), i)
    pygame.draw.circle(surface, eye_glow_bright, (2*size//3, size//4), 2)
    
    # 鼻子（倒三角形）
    nose_points = [
        (size//2, size//4 + 2),
        (size//2 - 4, size//4 + 10),
        (size//2 + 4, size//4 + 10)
    ]
    pygame.draw.polygon(surface, (80, 80, 90), nose_points)
    
    # 牙齿
    teeth_y = size//4 + 14
    for i in range(5):
        x = size//2 - 12 + i * 6
        pygame.draw.rect(surface, bone_light, (x, teeth_y, 4, 8))
        pygame.draw.rect(surface, bone_dark, (x, teeth_y, 4, 8), 1)
    
    return surface

def create_orc_image(size):
    """创建兽人怪物图像（改进版）"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 颜色定义
    skin_main = (80, 130, 80)
    skin_dark = (50, 100, 50)
    skin_light = (100, 160, 100)
    eye_color = (255, 80, 80)
    eye_bright = (255, 150, 150)
    muscle_color = (70, 110, 70)
    cloth_color = (80, 60, 40)
    
    # 阴影
    draw_shadow(surface, (size//6, size//3, 2*size//3, size//2), shadow_offset=3)
    
    # 身体（强壮的身体）
    body_rect = (size//5, size//3, 3*size//5, size//2)
    draw_gradient_ellipse(surface, body_rect, skin_dark, skin_light)
    
    # 胸肌
    pygame.draw.ellipse(surface, muscle_color, (size//4, size//3 + 5, size//4, size//5))
    pygame.draw.ellipse(surface, muscle_color, (size//2, size//3 + 5, size//4, size//5))
    
    # 手臂（突出的肌肉）
    arm_left_rect = (size//8, size//3, size//4, size//3)
    draw_gradient_ellipse(surface, arm_left_rect, skin_dark, skin_light)
    
    arm_right_rect = (5*size//8, size//3, size//4, size//3)
    draw_gradient_ellipse(surface, arm_right_rect, skin_dark, skin_light)
    
    # 腰带
    belt_y = size//3 + size//3
    pygame.draw.rect(surface, (120, 80, 40), (size//6, belt_y, 2*size//3, 8))
    pygame.draw.rect(surface, (180, 140, 60), (size//2 - 10, belt_y - 2, 20, 12))
    
    # 头部
    head_center = (size//2, size//4)
    head_radius = size//5
    draw_gradient_circle(surface, head_center, head_radius, skin_dark, skin_light)
    
    # 眼睛
    eye_y = size//4
    eye_radius = 6
    
    # 左眼
    pygame.draw.circle(surface, (50, 30, 30), (size//3, eye_y), eye_radius + 1)
    pygame.draw.circle(surface, eye_color, (size//3, eye_y), eye_radius)
    pygame.draw.circle(surface, eye_bright, (size//3, eye_y), 3)
    pygame.draw.circle(surface, (0, 0, 0), (size//3, eye_y), 2)
    
    # 右眼
    pygame.draw.circle(surface, (50, 30, 30), (2*size//3, eye_y), eye_radius + 1)
    pygame.draw.circle(surface, eye_color, (2*size//3, eye_y), eye_radius)
    pygame.draw.circle(surface, eye_bright, (2*size//3, eye_y), 3)
    pygame.draw.circle(surface, (0, 0, 0), (2*size//3, eye_y), 2)
    
    # 眉毛（凶狠的眉毛）
    brow_color = (40, 70, 40)
    pygame.draw.line(surface, brow_color, (size//3 - 10, eye_y - 10), (size//3 + 5, eye_y - 6), 3)
    pygame.draw.line(surface, brow_color, (2*size//3 + 10, eye_y - 10), (2*size//3 - 5, eye_y - 6), 3)
    
    # 鼻子
    pygame.draw.ellipse(surface, skin_dark, (size//2 - 6, eye_y + 4, 12, 8))
    
    # 嘴巴（露出獠牙）
    mouth_y = eye_y + 14
    pygame.draw.ellipse(surface, (30, 20, 20), (size//2 - 12, mouth_y, 24, 10))
    
    # 獠牙
    fang_color = (240, 240, 230)
    pygame.draw.rect(surface, fang_color, (size//2 - 10, mouth_y - 2, 5, 14))
    pygame.draw.rect(surface, fang_color, (size//2 + 5, mouth_y - 2, 5, 14))
    
    # 獠牙阴影
    pygame.draw.rect(surface, (180, 180, 160), (size//2 - 10, mouth_y - 2, 2, 14))
    pygame.draw.rect(surface, (180, 180, 160), (size//2 + 8, mouth_y - 2, 2, 14))
    
    return surface

def create_dragon_image(size):
    """创建龙Boss图像（改进版）"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 颜色定义
    body_main = (180, 40, 40)
    body_dark = (140, 30, 30)
    body_light = (220, 70, 70)
    belly_color = (200, 150, 100)
    horn_color = (255, 200, 100)
    horn_dark = (200, 150, 60)
    eye_color = (255, 200, 0)
    eye_bright = (255, 255, 100)
    wing_color = (120, 20, 20)
    wing_light = (160, 40, 40)
    
    # 阴影
    draw_shadow(surface, (size//8, size//4, 3*size//4, size//2), shadow_offset=5)
    
    # 身体
    body_rect = (size//6, size//3, 2*size//3, size//2)
    draw_gradient_ellipse(surface, body_rect, body_dark, body_light)
    
    # 腹部
    belly_rect = (size//4, size//3 + 10, size//2, size//3)
    draw_gradient_ellipse(surface, belly_rect, (150, 100, 60), belly_color)
    
    # 翅膀
    # 左翅膀
    wing_left_points = [
        (size//6, size//3),
        (size//12, size//8),
        (size//4, size//3)
    ]
    pygame.draw.polygon(surface, wing_color, wing_left_points)
    pygame.draw.polygon(surface, wing_light, [
        (size//6 + 5, size//3),
        (size//10, size//6),
        (size//4 - 5, size//3)
    ])
    
    # 翅膀纹理
    pygame.draw.line(surface, wing_color, (size//6, size//3), (size//12, size//8), 2)
    pygame.draw.line(surface, wing_color, (size//6 + 10, size//3), (size//12 + 5, size//6), 2)
    
    # 右翅膀
    wing_right_points = [
        (5*size//6, size//3),
        (11*size//12, size//8),
        (3*size//4, size//3)
    ]
    pygame.draw.polygon(surface, wing_color, wing_right_points)
    pygame.draw.polygon(surface, wing_light, [
        (5*size//6 - 5, size//3),
        (11*size//12 - 5, size//6),
        (3*size//4 + 5, size//3)
    ])
    
    # 翅膀纹理
    pygame.draw.line(surface, wing_color, (5*size//6, size//3), (11*size//12, size//8), 2)
    pygame.draw.line(surface, wing_color, (5*size//6 - 10, size//3), (11*size//12 - 5, size//6), 2)
    
    # 头部（更详细的龙头）
    head_x = 3*size//4
    head_y = size//5
    
    # 头主体
    head_rect = (head_x - size//6, head_y, size//4, size//5)
    draw_gradient_ellipse(surface, head_rect, body_dark, body_light)
    
    # 口鼻部
    snout_rect = (head_x + size//12, head_y + size//15, size//6, size//8)
    draw_gradient_ellipse(surface, snout_rect, body_dark, body_light)
    
    # 角
    # 左上角
    horn_points1 = [
        (head_x + 5, head_y),
        (head_x - 10, head_y - size//10),
        (head_x + 15, head_y + 5)
    ]
    pygame.draw.polygon(surface, horn_dark, horn_points1)
    pygame.draw.polygon(surface, horn_color, [
        (head_x + 6, head_y + 2),
        (head_x - 5, head_y - size//15),
        (head_x + 12, head_y + 6)
    ])
    
    # 右上角
    horn_points2 = [
        (head_x + 20, head_y + 5),
        (head_x + 35, head_y - size//12),
        (head_x + 25, head_y + 15)
    ]
    pygame.draw.polygon(surface, horn_dark, horn_points2)
    pygame.draw.polygon(surface, horn_color, [
        (head_x + 21, head_y + 7),
        (head_x + 30, head_y - size//18),
        (head_x + 24, head_y + 13)
    ])
    
    # 眼睛
    eye_x = head_x + size//15
    eye_y = head_y + size//12
    eye_radius = 10
    
    pygame.draw.ellipse(surface, (50, 20, 20), (eye_x - 2, eye_y - 2, eye_radius * 2 + 4, eye_radius + 4))
    pygame.draw.ellipse(surface, eye_color, (eye_x, eye_y, eye_radius * 2, eye_radius))
    pygame.draw.ellipse(surface, (50, 20, 0), (eye_x + 5, eye_y + 2, eye_radius, eye_radius - 2))
    pygame.draw.circle(surface, eye_bright, (eye_x + 7, eye_y + 3), 3)
    
    # 尾巴
    tail_points = [
        (size//6, 3*size//4),
        (size//12, 5*size//6),
        (size//6, 3*size//4 + 15)
    ]
    pygame.draw.polygon(surface, body_dark, tail_points)
    pygame.draw.polygon(surface, body_light, [
        (size//6 + 5, 3*size//4 + 5),
        (size//10, 5*size//6 - 5),
        (size//6 + 5, 3*size//4 + 18)
    ])
    
    # 尾巴尖刺
    pygame.draw.polygon(surface, (100, 20, 20), [
        (size//12, 5*size//6),
        (size//18, 11*size//12),
        (size//8, 5*size//6)
    ])
    
    return surface

def create_lich_image(size):
    """创建巫妖Boss图像（改进版）"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 颜色定义
    robe_main = (60, 30, 90)
    robe_dark = (40, 20, 70)
    robe_light = (90, 50, 130)
    bone_main = (200, 200, 190)
    bone_dark = (160, 160, 150)
    bone_light = (230, 230, 220)
    eye_glow = (120, 60, 255)
    eye_bright = (180, 120, 255)
    magic_color = (150, 100, 255)
    magic_bright = (200, 150, 255)
    
    # 阴影
    draw_shadow(surface, (size//6, size//4, 2*size//3, size//2), shadow_offset=4)
    
    # 法袍（飘逸的效果）
    robe_rect = (size//5, size//3, 3*size//5, size//2)
    draw_gradient_ellipse(surface, robe_rect, robe_dark, robe_light)
    
    # 法袍装饰边
    pygame.draw.ellipse(surface, robe_light, (size//5 + 5, size//3 + 5, 3*size//5 - 10, size//4), 3)
    
    # 法袍底部波浪边
    for i in range(5):
        x = size//5 + i * (size//6)
        pygame.draw.ellipse(surface, robe_dark, (x, 3*size//4 - 10, size//8, 20))
    
    # 头部（骷髅头）
    head_center = (size//2, size//4)
    head_radius = size//5
    
    draw_gradient_circle(surface, head_center, head_radius, bone_dark, bone_light)
    
    # 法师帽
    hat_points = [
        (size//2, 5),
        (size//3 - 5, size//4 - 5),
        (2*size//3 + 5, size//4 - 5)
    ]
    pygame.draw.polygon(surface, robe_dark, hat_points)
    pygame.draw.polygon(surface, robe_main, [
        (size//2, 10),
        (size//3, size//4 - 2),
        (2*size//3, size//4 - 2)
    ])
    
    # 帽檐
    brim_rect = (size//4 - 8, size//4 - 10, size//2 + 16, size//10 + 8)
    pygame.draw.ellipse(surface, robe_dark, brim_rect)
    pygame.draw.ellipse(surface, robe_main, (size//4 - 3, size//4 - 6, size//2 + 6, size//10 + 2))
    
    # 帽子装饰带（金色）
    pygame.draw.rect(surface, (200, 150, 50), (size//4 - 3, size//4 - 5, size//2 + 6, 5))
    pygame.draw.rect(surface, (150, 100, 255), (size//2 - 8, size//4 - 8, 16, 12))
    
    # 眼眶
    eye_socket_radius = 7
    
    # 左眼窝
    pygame.draw.circle(surface, (30, 30, 40), (size//3, size//4), eye_socket_radius + 2)
    pygame.draw.circle(surface, (20, 20, 30), (size//3, size//4), eye_socket_radius)
    
    # 右眼窝
    pygame.draw.circle(surface, (30, 30, 40), (2*size//3, size//4), eye_socket_radius + 2)
    pygame.draw.circle(surface, (20, 20, 30), (2*size//3, size//4), eye_socket_radius)
    
    # 发光眼睛（紫色魔法光芒）
    glow_radius = 5
    
    # 左眼
    for i in range(glow_radius, 0, -1):
        alpha = int(180 * (i / glow_radius))
        pygame.draw.circle(surface, (*magic_color, alpha), (size//3, size//4), i)
    pygame.draw.circle(surface, magic_bright, (size//3, size//4), 2)
    
    # 右眼
    for i in range(glow_radius, 0, -1):
        alpha = int(180 * (i / glow_radius))
        pygame.draw.circle(surface, (*magic_color, alpha), (2*size//3, size//4), i)
    pygame.draw.circle(surface, magic_bright, (2*size//3, size//4), 2)
    
    # 鼻子
    nose_points = [
        (size//2, size//4 + 3),
        (size//2 - 5, size//4 + 12),
        (size//2 + 5, size//4 + 12)
    ]
    pygame.draw.polygon(surface, (70, 70, 80), nose_points)
    
    # 法杖
    staff_x = 3*size//4 - 3
    staff_top_y = size//10
    
    # 法杖杆
    pygame.draw.rect(surface, (60, 40, 80), (staff_x, size//6, 10, size//2 + 10))
    pygame.draw.rect(surface, (80, 60, 100), (staff_x + 2, size//6, 3, size//2 + 10))
    
    # 法杖顶部宝石
    gem_center = (staff_x + 5, staff_top_y + 8)
    
    # 宝石光晕
    for i in range(15, 5, -1):
        alpha = int(150 * (1 - (i - 5) / 10))
        pygame.draw.circle(surface, (*magic_color, alpha), gem_center, i)
    
    # 宝石本体
    draw_gradient_circle(surface, gem_center, 12, (100, 50, 200), (180, 120, 255))
    
    # 宝石高光
    pygame.draw.circle(surface, (255, 255, 255, 100), (gem_center[0] - 3, gem_center[1] - 3), 4)
    
    return surface

def create_demon_image(size):
    """创建恶魔Boss图像（改进版）"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 颜色定义
    body_main = (160, 0, 0)
    body_dark = (120, 0, 0)
    body_light = (200, 30, 30)
    skin_color = (180, 20, 20)
    horn_color = (255, 120, 60)
    horn_dark = (200, 80, 30)
    eye_color = (255, 50, 50)
    eye_bright = (255, 150, 150)
    claw_color = (180, 140, 80)
    
    # 阴影
    draw_shadow(surface, (size//6, size//4, 2*size//3, size//2), shadow_offset=5)
    
    # 身体
    body_rect = (size//5, size//3, 3*size//5, size//2)
    draw_gradient_ellipse(surface, body_rect, body_dark, body_light)
    
    # 肌肉线条
    pygame.draw.ellipse(surface, skin_color, (size//4, size//3 + 8, size//5, size//6))
    pygame.draw.ellipse(surface, skin_color, (size//2 + 5, size//3 + 8, size//5, size//6))
    
    # 手臂
    arm_left_rect = (size//8, size//3, size//4, size//3)
    draw_gradient_ellipse(surface, arm_left_rect, body_dark, body_light)
    
    arm_right_rect = (5*size//8, size//3, size//4, size//3)
    draw_gradient_ellipse(surface, arm_right_rect, body_dark, body_light)
    
    # 爪子
    claw_y = size//3 + size//4
    for i in range(3):
        # 左爪
        pygame.draw.rect(surface, claw_color, (size//10 + i * 8, claw_y, 5, 15))
        # 右爪
        pygame.draw.rect(surface, claw_color, (3*size//4 + i * 8, claw_y, 5, 15))
    
    # 头部
    head_center = (size//2, size//4)
    head_radius = size//5
    
    draw_gradient_circle(surface, head_center, head_radius, body_dark, body_light)
    
    # 角
    # 左角
    horn_left_points = [
        (size//3, size//5),
        (size//5, size//15),
        (size//3, size//4)
    ]
    pygame.draw.polygon(surface, horn_dark, horn_left_points)
    pygame.draw.polygon(surface, horn_color, [
        (size//3 + 3, size//5 + 2),
        (size//5 + 5, size//12),
        (size//3 + 3, size//4 - 2)
    ])
    
    # 右角
    horn_right_points = [
        (2*size//3, size//5),
        (4*size//5, size//15),
        (2*size//3, size//4)
    ]
    pygame.draw.polygon(surface, horn_dark, horn_right_points)
    pygame.draw.polygon(surface, horn_color, [
        (2*size//3 - 3, size//5 + 2),
        (4*size//5 - 5, size//12),
        (2*size//3 - 3, size//4 - 2)
    ])
    
    # 眼睛
    eye_y = size//4
    eye_radius = 8
    
    # 左眼
    pygame.draw.ellipse(surface, (50, 10, 10), (size//3 - eye_radius - 2, eye_y - eye_radius//2 - 2, eye_radius * 2 + 4, eye_radius + 4))
    pygame.draw.ellipse(surface, eye_color, (size//3 - eye_radius, eye_y - eye_radius//2, eye_radius * 2, eye_radius))
    pygame.draw.ellipse(surface, (30, 0, 0), (size//3 - eye_radius//2 - 2, eye_y - eye_radius//4, eye_radius + 4, eye_radius//2 + 2))
    pygame.draw.circle(surface, eye_bright, (size//3, eye_y), 3)
    
    # 右眼
    pygame.draw.ellipse(surface, (50, 10, 10), (2*size//3 - eye_radius - 2, eye_y - eye_radius//2 - 2, eye_radius * 2 + 4, eye_radius + 4))
    pygame.draw.ellipse(surface, eye_color, (2*size//3 - eye_radius, eye_y - eye_radius//2, eye_radius * 2, eye_radius))
    pygame.draw.ellipse(surface, (30, 0, 0), (2*size//3 - eye_radius//2 - 2, eye_y - eye_radius//4, eye_radius + 4, eye_radius//2 + 2))
    pygame.draw.circle(surface, eye_bright, (2*size//3, eye_y), 3)
    
    # 眉毛（凶狠的眉骨）
    brow_color = (80, 10, 10)
    pygame.draw.ellipse(surface, brow_color, (size//3 - eye_radius - 5, eye_y - eye_radius - 5, eye_radius * 2 + 10, 8))
    pygame.draw.ellipse(surface, brow_color, (2*size//3 - eye_radius - 5, eye_y - eye_radius - 5, eye_radius * 2 + 10, 8))
    
    # 嘴巴（露出獠牙）
    mouth_y = eye_y + 15
    mouth_rect = (size//2 - 18, mouth_y, 36, 16)
    pygame.draw.ellipse(surface, (30, 10, 10), mouth_rect)
    
    # 獠牙
    fang_color = (240, 240, 230)
    pygame.draw.rect(surface, fang_color, (size//2 - 14, mouth_y - 4, 6, 18))
    pygame.draw.rect(surface, fang_color, (size//2 + 8, mouth_y - 4, 6, 18))
    
    # 獠牙阴影
    pygame.draw.rect(surface, (180, 180, 160), (size//2 - 14, mouth_y - 4, 2, 18))
    pygame.draw.rect(surface, (180, 180, 160), (size//2 + 12, mouth_y - 4, 2, 18))
    
    # 小獠牙
    pygame.draw.rect(surface, fang_color, (size//2 - 6, mouth_y - 2, 4, 12))
    pygame.draw.rect(surface, fang_color, (size//2 + 2, mouth_y - 2, 4, 12))
    
    # 尾巴
    tail_points = [
        (size//5, 3*size//4),
        (size//12, 5*size//6),
        (size//6, 3*size//4 + 12)
    ]
    pygame.draw.polygon(surface, body_dark, tail_points)
    pygame.draw.polygon(surface, body_light, [
        (size//5 + 5, 3*size//4 + 5),
        (size//10, 5*size//6 - 5),
        (size//6 + 3, 3*size//4 + 15)
    ])
    
    # 尾刺
    pygame.draw.polygon(surface, (100, 0, 0), [
        (size//12, 5*size//6),
        (size//18, 11*size//12),
        (size//8, 5*size//6)
    ])
    pygame.draw.polygon(surface, (180, 50, 50), [
        (size//12 + 2, 5*size//6 + 2),
        (size//15, 11*size//12 - 5),
        (size//8 - 2, 5*size//6 + 2)
    ])
    
    return surface

def create_element_icon(element, size=50):
    """创建元素图标（改进版）"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    
    # 中心
    cx, cy = size // 2, size // 2
    
    if element == ELEMENT_FIRE:
        # 火焰图标（更华丽的火焰）
        colors = [
            (255, 50, 0),    # 深红
            (255, 100, 0),   # 红
            (255, 150, 0),   # 橙
            (255, 200, 0),   # 黄
            (255, 255, 200)  # 亮黄
        ]
        
        # 外层火焰
        pygame.draw.polygon(surface, colors[0], [
            (cx, 3),
            (size//6, size - 8),
            (cx, size - 20),
            (5*size//6, size - 8)
        ])
        
        # 中层火焰
        pygame.draw.polygon(surface, colors[1], [
            (cx, 12),
            (size//5, size - 15),
            (cx, size - 28),
            (4*size//5, size - 15)
        ])
        
        # 内层火焰
        pygame.draw.polygon(surface, colors[2], [
            (cx, 22),
            (size//4, size - 20),
            (cx, size - 35),
            (3*size//4, size - 20)
        ])
        
        # 核心
        pygame.draw.polygon(surface, colors[3], [
            (cx, 30),
            (size//3, size - 25),
            (cx, size - 40),
            (2*size//3, size - 25)
        ])
        
        # 最亮核心
        pygame.draw.polygon(surface, colors[4], [
            (cx, 35),
            (size//2 - 5, size - 30),
            (cx, size - 42),
            (size//2 + 5, size - 30)
        ])
        
        # 高光效果
        pygame.draw.ellipse(surface, (255, 255, 255, 80), (cx - 8, 18, 16, 10))
        
    elif element == ELEMENT_ICE:
        # 冰图标（六边形冰晶）
        colors = [
            (0, 150, 255),   # 深蓝
            (50, 180, 255),  # 蓝
            (100, 220, 255), # 浅蓝
            (200, 240, 255)  # 最亮
        ]
        
        # 外层六边形
        pygame.draw.polygon(surface, colors[0], [
            (cx, 3),
            (size//6, size//4),
            (size//6, 3*size//4),
            (cx, size - 3),
            (5*size//6, 3*size//4),
            (5*size//6, size//4)
        ])
        
        # 中层六边形
        pygame.draw.polygon(surface, colors[1], [
            (cx, 10),
            (size//5, size//4 + 5),
            (size//5, 3*size//4 - 5),
            (cx, size - 10),
            (4*size//5, 3*size//4 - 5),
            (4*size//5, size//4 + 5)
        ])
        
        # 内层六边形
        pygame.draw.polygon(surface, colors[2], [
            (cx, 18),
            (size//4, size//4 + 10),
            (size//4, 3*size//4 - 10),
            (cx, size - 18),
            (3*size//4, 3*size//4 - 10),
            (3*size//4, size//4 + 10)
        ])
        
        # 核心六边形
        pygame.draw.polygon(surface, colors[3], [
            (cx, 25),
            (size//3, size//4 + 15),
            (size//3, 3*size//4 - 15),
            (cx, size - 25),
            (2*size//3, 3*size//4 - 15),
            (2*size//3, size//4 + 15)
        ])
        
        # 冰晶纹理（十字线）
        pygame.draw.line(surface, (255, 255, 255, 100), (cx, 8), (cx, size - 8), 2)
        pygame.draw.line(surface, (255, 255, 255, 100), (8, cy), (size - 8, cy), 2)
        
        # 高光
        pygame.draw.circle(surface, (255, 255, 255, 120), (cx - 8, cy - 8), 5)
        
    elif element == ELEMENT_THUNDER:
        # 雷图标（闪电）
        colors = [
            (200, 200, 0),   # 深黄
            (255, 255, 0),   # 黄
            (255, 255, 100), # 浅黄
            (255, 255, 200)  # 最亮
        ]
        
        # 光晕背景
        for i in range(20, 8, -1):
            alpha = int(80 * (i / 20))
            pygame.draw.circle(surface, (255, 255, 0, alpha), (cx, cy), i + 3)
        
        # 外层闪电
        pygame.draw.polygon(surface, colors[0], [
            (cx + 8, 3),
            (size//3 + 5, cy),
            (cx + 3, cy),
            (cx - 8, size - 3),
            (2*size//3 - 5, cy),
            (cx - 3, cy)
        ])
        
        # 中层闪电
        pygame.draw.polygon(surface, colors[1], [
            (cx + 6, 8),
            (size//3 + 8, cy - 5),
            (cx + 2, cy - 2),
            (cx - 6, size - 8),
            (2*size//3 - 8, cy + 5),
            (cx - 2, cy + 2)
        ])
        
        # 内层闪电
        pygame.draw.polygon(surface, colors[2], [
            (cx + 4, 12),
            (size//3 + 10, cy - 8),
            (cx + 1, cy - 4),
            (cx - 4, size - 12),
            (2*size//3 - 10, cy + 8),
            (cx - 1, cy + 4)
        ])
        
        # 核心闪电
        pygame.draw.polygon(surface, colors[3], [
            (cx + 2, 16),
            (size//3 + 12, cy - 10),
            (cx, cy - 5),
            (cx - 2, size - 16),
            (2*size//3 - 12, cy + 10),
            (cx, cy + 5)
        ])
        
        # 电弧效果
        pygame.draw.line(surface, (255, 255, 255, 150), (cx + 5, 15), (cx + 10, cy - 5), 1)
        pygame.draw.line(surface, (255, 255, 255, 150), (cx - 5, size - 20), (cx - 10, cy + 5), 1)
    
    return surface

def create_spell_effect(spell_type, size):
    """创建法术特效（改进版）"""
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    center = (size // 2, size // 2)
    
    # 根据法术类型定义颜色
    color_schemes = {
        "fireball": [(255, 50, 0), (255, 100, 0), (255, 150, 0), (255, 200, 0), (255, 255, 150)],
        "ice_arrow": [(0, 100, 255), (50, 150, 255), (100, 200, 255), (150, 230, 255), (200, 245, 255)],
        "thunder": [(200, 200, 0), (255, 255, 0), (255, 255, 100), (255, 255, 180), (255, 255, 230)],
        "steam": [(180, 180, 220), (200, 200, 240), (220, 220, 250), (240, 240, 255), (255, 255, 255)],
        "fire_thunder": [(255, 30, 0), (255, 80, 0), (255, 130, 0), (255, 180, 0), (255, 255, 0)],
        "ice_thunder": [(30, 100, 255), (80, 150, 255), (130, 200, 255), (180, 230, 255), (220, 245, 255)],
        "element_storm": [(120, 0, 255), (180, 50, 255), (220, 100, 255), (240, 150, 255), (255, 200, 255)]
    }
    
    colors = color_schemes.get(spell_type, [(100, 100, 100), (150, 150, 150), (200, 200, 200)])
    
    # 外层光晕
    for i in range(size // 2, size // 4, -1):
        ratio = (i - size // 4) / (size // 4)
        color_idx = min(len(colors) - 1, int((1 - ratio) * len(colors)))
        alpha = int(100 * ratio)
        pygame.draw.circle(surface, (*colors[color_idx], alpha), center, i)
    
    # 主圆形渐变
    for i in range(size // 2, 0, -1):
        ratio = i / (size // 2)
        color_idx = min(len(colors) - 1, int((1 - ratio) * len(colors)))
        alpha = int(150 + 100 * ratio)
        pygame.draw.circle(surface, (*colors[color_idx], min(255, alpha)), center, i)
    
    # 核心亮点
    pygame.draw.circle(surface, (255, 255, 255, 255), center, size // 8)
    
    # 高光效果
    highlight_pos = (center[0] - size // 10, center[1] - size // 10)
    pygame.draw.circle(surface, (255, 255, 255, 150), highlight_pos, size // 12)
    
    return surface

def create_background(size_width=SCREEN_WIDTH, size_height=SCREEN_HEIGHT):
    """创建地图背景（改进版）"""
    surface = pygame.Surface((size_width, size_height))
    
    # 天空渐变（更丰富的颜色）
    for y in range(size_height - 150):
        # 从深蓝到浅蓝的渐变
        ratio = y / (size_height - 150)
        r = int(30 + ratio * 70)
        g = int(60 + ratio * 100)
        b = int(100 + ratio * 80)
        color = (r, g, b)
        pygame.draw.line(surface, color, (0, y), (size_width, y))
    
    # 远景山脉（多层）
    # 最远层
    mountain_color = (40, 60, 80)
    pygame.draw.polygon(surface, mountain_color, [
        (0, size_height - 250),
        (size_width // 5, size_height - 400),
        (size_width // 3, size_height - 350),
        (size_width // 2, size_height - 380),
        (2*size_width // 3, size_height - 340),
        (4*size_width // 5, size_height - 370),
        (size_width, size_height - 250),
        (size_width, size_height - 150),
        (0, size_height - 150)
    ])
    
    # 中间层
    mountain_color = (50, 70, 90)
    pygame.draw.polygon(surface, mountain_color, [
        (0, size_height - 220),
        (size_width // 4, size_height - 350),
        (size_width // 2, size_height - 300),
        (3*size_width // 4, size_height - 330),
        (size_width, size_height - 220),
        (size_width, size_height - 150),
        (0, size_height - 150)
    ])
    
    # 近景装饰（废墟/石柱）
    pillar_color = (70, 60, 50)
    pillar_highlight = (90, 80, 70)
    
    # 左柱
    pygame.draw.rect(surface, pillar_color, (80, size_height - 250, 40, 100))
    pygame.draw.rect(surface, pillar_highlight, (82, size_height - 250, 8, 100))
    pygame.draw.rect(surface, (100, 90, 80), (70, size_height - 265, 60, 20))
    
    # 右柱（破损）
    pygame.draw.rect(surface, pillar_color, (size_width - 150, size_height - 230, 45, 80))
    pygame.draw.rect(surface, pillar_highlight, (size_width - 148, size_height - 230, 8, 80))
    pygame.draw.rect(surface, (100, 90, 80), (size_width - 160, size_height - 245, 65, 20))
    
    # 破损部分
    pygame.draw.polygon(surface, (80, 70, 60), [
        (size_width - 150, size_height - 230),
        (size_width - 130, size_height - 260),
        (size_width - 105, size_height - 230)
    ])
    
    # 地面
    ground_color = (80, 60, 40)
    ground_rect = pygame.Rect(0, size_height - 150, size_width, 150)
    pygame.draw.rect(surface, ground_color, ground_rect)
    
    # 地面纹理（石块）
    for x in range(0, size_width, 40):
        for y in range(size_height - 150, size_height, 30):
            pygame.draw.rect(surface, (90, 70, 50), (x, y, 35, 25), 1)
    
    # 地面高光
    for x in range(5, size_width, 80):
        for y in range(size_height - 145, size_height, 60):
            pygame.draw.rect(surface, (100, 80, 60), (x, y, 15, 10))
    
    # 地面边框
    pygame.draw.rect(surface, (120, 100, 80), ground_rect, 4)
    
    # 装饰性石块
    stone_positions = [
        (100, size_height - 140, 30),
        (size_width - 150, size_height - 135, 35),
        (size_width // 2 - 200, size_height - 145, 25),
        (size_width // 2 + 200, size_height - 142, 28)
    ]
    for x, y, stone_size in stone_positions:
        pygame.draw.ellipse(surface, (100, 100, 100), (x, y, stone_size, stone_size * 2 // 3))
        pygame.draw.ellipse(surface, (120, 120, 120), (x + 2, y + 2, stone_size - 4, stone_size * 2 // 3 - 4))
    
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