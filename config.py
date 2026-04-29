# 游戏配置文件
# UTF-8编码

# 屏幕设置
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
FPS = 60
TITLE = "法术组合战斗游戏"

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
CYAN = (0, 255, 255)
DARK_GRAY = (50, 50, 50)
LIGHT_GRAY = (200, 200, 200)

# 元素类型
ELEMENT_FIRE = "fire"
ELEMENT_ICE = "ice"
ELEMENT_THUNDER = "thunder"

# 元素颜色
ELEMENT_COLORS = {
    ELEMENT_FIRE: (255, 100, 0),
    ELEMENT_ICE: (0, 200, 255),
    ELEMENT_THUNDER: (255, 255, 0)
}

# 玩家设置
PLAYER_MAX_HP = 100
PLAYER_MAX_MP = 100
PLAYER_MP_REGEN = 0.5
PLAYER_SPEED = 5
PLAYER_SIZE = 64

# 怪物设置
MONSTER_TYPES = {
    "slime": {"hp": 30, "damage": 5, "speed": 1.5, "size": 40, "color": (0, 255, 100)},
    "goblin": {"hp": 50, "damage": 10, "speed": 2, "size": 48, "color": (150, 100, 50)},
    "skeleton": {"hp": 40, "damage": 8, "speed": 2.5, "size": 45, "color": (220, 220, 220)},
    "orc": {"hp": 80, "damage": 15, "speed": 1.2, "size": 56, "color": (100, 150, 100)}
}

# Boss设置
BOSS_TYPES = {
    "dragon": {"hp": 300, "damage": 25, "speed": 1, "size": 120, "color": (200, 50, 50)},
    "lich": {"hp": 200, "damage": 20, "speed": 1.5, "size": 90, "color": (100, 50, 150)},
    "demon": {"hp": 250, "damage": 30, "speed": 1.2, "size": 100, "color": (180, 0, 0)}
}

# 技能系统
SKILL_COMBINATIONS = {
    # 单元素技能
    (ELEMENT_FIRE,): {
        "name": "火球术",
        "damage": 15,
        "mp_cost": 10,
        "cooldown": 1000,
        "range": 400,
        "speed": 8,
        "description": "发射一颗火球造成伤害"
    },
    (ELEMENT_ICE,): {
        "name": "冰霜箭",
        "damage": 10,
        "mp_cost": 8,
        "cooldown": 800,
        "range": 500,
        "speed": 10,
        "slow_effect": 0.5,
        "slow_duration": 2000,
        "description": "发射冰霜箭，减速敌人"
    },
    (ELEMENT_THUNDER,): {
        "name": "雷击",
        "damage": 20,
        "mp_cost": 15,
        "cooldown": 1500,
        "range": 350,
        "speed": 15,
        "stun_duration": 500,
        "description": "召唤闪电，眩晕敌人"
    },
    
    # 双元素技能
    (ELEMENT_FIRE, ELEMENT_ICE): {
        "name": "蒸汽冲击",
        "damage": 25,
        "mp_cost": 20,
        "cooldown": 2000,
        "range": 300,
        "aoe_radius": 100,
        "speed": 6,
        "description": "火冰结合产生蒸汽爆炸，范围伤害"
    },
    (ELEMENT_FIRE, ELEMENT_THUNDER): {
        "name": "雷火炼狱",
        "damage": 35,
        "mp_cost": 25,
        "cooldown": 2500,
        "range": 350,
        "aoe_radius": 80,
        "speed": 7,
        "burn_damage": 5,
        "burn_duration": 3000,
        "description": "火雷结合，造成爆炸并灼烧敌人"
    },
    (ELEMENT_ICE, ELEMENT_THUNDER): {
        "name": "冰霜雷暴",
        "damage": 30,
        "mp_cost": 22,
        "cooldown": 2200,
        "range": 400,
        "aoe_radius": 90,
        "speed": 8,
        "freeze_chance": 0.3,
        "freeze_duration": 1500,
        "description": "冰雷结合，有几率冻结敌人"
    },
    
    # 三元素技能
    (ELEMENT_FIRE, ELEMENT_ICE, ELEMENT_THUNDER): {
        "name": "元素风暴",
        "damage": 50,
        "mp_cost": 40,
        "cooldown": 4000,
        "range": 450,
        "aoe_radius": 150,
        "speed": 5,
        "description": "三元素结合的终极技能，大范围毁灭性伤害"
    }
}

# 关卡波次设置
WAVE_CONFIG = {
    1: {
        "monsters": [
            {"type": "slime", "count": 3, "interval": 2000}
        ],
        "is_boss_wave": False
    },
    2: {
        "monsters": [
            {"type": "slime", "count": 4, "interval": 1500},
            {"type": "goblin", "count": 2, "interval": 2000, "delay": 5000}
        ],
        "is_boss_wave": False
    },
    3: {
        "monsters": [
            {"type": "goblin", "count": 4, "interval": 1500}
        ],
        "is_boss_wave": False
    },
    4: {
        "monsters": [
            {"type": "skeleton", "count": 3, "interval": 2000},
            {"type": "goblin", "count": 3, "interval": 1500, "delay": 4000}
        ],
        "is_boss_wave": False
    },
    5: {
        "monsters": [
            {"type": "dragon", "count": 1, "interval": 0}
        ],
        "is_boss_wave": True
    },
    6: {
        "monsters": [
            {"type": "orc", "count": 3, "interval": 2500},
            {"type": "skeleton", "count": 4, "interval": 1500, "delay": 5000}
        ],
        "is_boss_wave": False
    },
    7: {
        "monsters": [
            {"type": "orc", "count": 4, "interval": 2000},
            {"type": "goblin", "count": 5, "interval": 1000, "delay": 3000}
        ],
        "is_boss_wave": False
    },
    8: {
        "monsters": [
            {"type": "lich", "count": 1, "interval": 0}
        ],
        "is_boss_wave": True
    },
    9: {
        "monsters": [
            {"type": "orc", "count": 5, "interval": 1500},
            {"type": "skeleton", "count": 5, "interval": 1200, "delay": 4000}
        ],
        "is_boss_wave": False
    },
    10: {
        "monsters": [
            {"type": "demon", "count": 1, "interval": 0}
        ],
        "is_boss_wave": True
    }
}

# 路径设置
ASSETS_PATH = "assets"
CHARACTERS_PATH = f"{ASSETS_PATH}/characters"
MONSTERS_PATH = f"{ASSETS_PATH}/monsters"
ELEMENTS_PATH = f"{ASSETS_PATH}/elements"
SPELLS_PATH = f"{ASSETS_PATH}/spells"
BACKGROUNDS_PATH = f"{ASSETS_PATH}/backgrounds"
