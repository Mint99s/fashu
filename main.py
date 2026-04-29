# 法术组合战斗游戏 - 主程序
# UTF-8编码

import pygame
import sys
from config import *
from utils import *
from resource_loader import resource_loader
from player import Player
from monster import MonsterManager
from spell_system import SpellManager
from wave_system import WaveSystem

class Game:
    """游戏主类"""
    
    def __init__(self):
        """初始化游戏"""
        # 初始化Pygame
        pygame.init()
        
        # 设置编码
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
        
        # 创建窗口
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        
        # 时钟
        self.clock = pygame.time.Clock()
        self.dt = 0
        
        # 游戏状态
        self.game_state = "menu"  # menu, playing, paused, game_over, victory
        
        # 加载资源
        resource_loader.load_all_resources()
        self.background = resource_loader.get_background()
        
        # 初始化游戏对象
        self._init_game_objects()
        
        # 鼠标位置
        self.mouse_pos = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        
    def _init_game_objects(self):
        """初始化游戏对象"""
        # 玩家
        self.player = Player(SCREEN_WIDTH // 2 - PLAYER_SIZE // 2, SCREEN_HEIGHT - 300)
        
        # 怪物管理器
        self.monster_manager = MonsterManager()
        
        # 法术管理器
        self.spell_manager = SpellManager()
        
        # 波次系统
        self.wave_system = WaveSystem(self.monster_manager)
        
    def run(self):
        """运行游戏主循环"""
        print("游戏启动中...")
        
        while True:
            # 处理事件
            self._handle_events()
            
            # 更新游戏
            self._update()
            
            # 渲染
            self._render()
            
            # 控制帧率
            self.dt = self.clock.tick(FPS)
            
    def _handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            # 退出事件
            if event.type == pygame.QUIT:
                self._quit_game()
                
            # 鼠标移动
            elif event.type == pygame.MOUSEMOTION:
                self.mouse_pos = event.pos
                
            # 鼠标点击
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if self.game_state == "playing":
                    # 右键点击或中键点击也可以释放技能
                    if event.button in (1, 2, 3):
                        self._cast_spell_at_mouse()
                        
            # 键盘事件
            elif event.type == pygame.KEYDOWN:
                # 菜单状态
                if self.game_state == "menu":
                    if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        self._start_game()
                        
                # 游戏中
                elif self.game_state == "playing":
                    # 处理玩家输入
                    skill_data = self.player.handle_input(event)
                    if skill_data:
                        # 向鼠标位置释放技能
                        self._cast_spell(skill_data, self.mouse_pos)
                        
                    # 暂停
                    if event.key == pygame.K_p or event.key == pygame.K_ESCAPE:
                        self.game_state = "paused"
                        
                    # 波次完成后继续
                    if event.key == pygame.K_SPACE:
                        if self.wave_system.is_wave_complete():
                            if self.wave_system.get_current_wave() < self.wave_system.get_max_waves():
                                self.wave_system.start_wave(self.wave_system.get_current_wave() + 1)
                            else:
                                # 所有波次完成，游戏胜利
                                self.game_state = "victory"
                                
                # 暂停状态
                elif self.game_state == "paused":
                    if event.key == pygame.K_p or event.key == pygame.K_ESCAPE:
                        self.game_state = "playing"
                        
                # 游戏结束
                elif self.game_state == "game_over" or self.game_state == "victory":
                    if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        self._restart_game()
                        
            # 键盘释放
            elif event.type == pygame.KEYUP:
                if self.game_state == "playing":
                    self.player.handle_input(event)
                    
    def _cast_spell_at_mouse(self):
        """向鼠标位置释放技能"""
        if not self.player.selected_elements:
            return
            
        # 对元素进行排序以匹配技能组合键
        elements_tuple = tuple(sorted(self.player.selected_elements))
        
        # 检查是否有对应的技能
        if elements_tuple not in SKILL_COMBINATIONS:
            if tuple(self.player.selected_elements) not in SKILL_COMBINATIONS:
                return
            elements_tuple = tuple(self.player.selected_elements)
            
        skill_config = SKILL_COMBINATIONS[elements_tuple]
        
        # 检查冷却
        if self.player.get_remaining_cooldown(skill_config["name"]) > 0:
            return
            
        # 检查法力值
        if self.player.current_mp < skill_config["mp_cost"]:
            return
            
        # 扣除法力值
        self.player.current_mp -= skill_config["mp_cost"]
        
        # 设置冷却
        current_time = pygame.time.get_ticks()
        self.player.last_skill_time[skill_config["name"]] = current_time + skill_config["cooldown"]
        
        # 清空已选元素
        self.player.selected_elements = []
        
        # 释放技能
        start_pos = (self.player.x + self.player.width // 2, self.player.y + self.player.height // 2)
        self.spell_manager.cast_spell(start_pos, self.mouse_pos, skill_config, elements_tuple)
        
    def _cast_spell(self, skill_data, target_pos):
        """释放技能"""
        if not skill_data:
            return
            
        start_pos = skill_data["start_pos"]
        skill_config = skill_data["config"]
        elements = skill_data["elements"]
        
        self.spell_manager.cast_spell(start_pos, target_pos, skill_config, elements)
        
    def _update(self):
        """更新游戏"""
        if self.game_state == "playing":
            # 更新玩家
            self.player.update(self.dt)
            
            # 检查玩家是否死亡
            if not self.player.alive:
                self.game_state = "game_over"
                return
                
            # 更新波次系统
            self.wave_system.update()
            
            # 获取玩家位置
            player_pos = (self.player.x + self.player.width // 2, self.player.y + self.player.height // 2)
            
            # 更新怪物
            self.monster_manager.update(self.dt, player_pos)
            
            # 检查怪物攻击
            self._check_monster_attacks(player_pos)
            
            # 更新法术
            self.spell_manager.update(self.dt, self.monster_manager.get_all_monsters())
            
    def _check_monster_attacks(self, player_pos):
        """检查怪物攻击"""
        for monster in self.monster_manager.get_all_monsters():
            if monster.can_attack(player_pos):
                # 怪物攻击玩家
                if self.player.take_damage(monster.damage):
                    # 只有真正造成伤害时才设置冷却
                    monster.last_attack_time = pygame.time.get_ticks()
                
    def _render(self):
        """渲染游戏"""
        # 绘制背景
        self.screen.blit(self.background, (0, 0))
        
        # 根据游戏状态渲染
        if self.game_state == "menu":
            self._render_menu()
        elif self.game_state == "playing" or self.game_state == "paused":
            self._render_game()
            if self.game_state == "paused":
                self._render_pause()
        elif self.game_state == "game_over":
            self._render_game_over()
        elif self.game_state == "victory":
            self._render_victory()
            
        # 更新显示
        pygame.display.flip()
        
    def _render_menu(self):
        """渲染菜单"""
        # 标题
        draw_text(self.screen, TITLE, 64, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4, PURPLE, center=True)
        draw_text(self.screen, "法术组合战斗游戏", 32, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4 + 80, WHITE, center=True)
        
        # 操作说明
        instructions = [
            "操作说明:",
            "方向键/WASD - 移动",
            "数字键 1/2/3 - 选择元素 (火/冰/雷)",
            "空格/鼠标点击 - 释放技能",
            "P/ESC - 暂停游戏"
        ]
        
        for i, text in enumerate(instructions):
            draw_text(self.screen, text, 20, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + i * 30, LIGHT_GRAY, center=True)
            
        # 开始提示
        draw_text(self.screen, "按空格或回车开始游戏", 28, SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100, YELLOW, center=True)
        
    def _render_game(self):
        """渲染游戏画面"""
        # 绘制法术
        self.spell_manager.draw(self.screen)
        
        # 绘制怪物
        self.monster_manager.draw(self.screen)
        
        # 绘制玩家
        self.player.draw(self.screen)
        
        # 绘制瞄准线（从玩家到鼠标）
        if self.player.selected_elements:
            player_center = (self.player.x + self.player.width // 2, self.player.y + self.player.height // 2)
            pygame.draw.line(self.screen, YELLOW, player_center, self.mouse_pos, 2)
            pygame.draw.circle(self.screen, YELLOW, self.mouse_pos, 8, 2)
            
        # 绘制UI
        self._render_ui()
        
    def _render_ui(self):
        """渲染UI"""
        # 玩家UI
        self.player.draw_ui(self.screen)
        
        # 波次UI
        self.wave_system.draw_ui(self.screen)
        
        # 显示技能列表
        self._render_skill_list()
        
    def _render_skill_list(self):
        """渲染技能列表"""
        skill_list_x = SCREEN_WIDTH - 220
        skill_list_y = 20
        
        draw_text(self.screen, "可用技能:", 16, skill_list_x, skill_list_y, WHITE)
        
        # 显示所有技能组合
        y_offset = 45
        for elements, config in SKILL_COMBINATIONS.items():
            skill_name = config["name"]
            mp_cost = config["mp_cost"]
            cooldown = config["cooldown"] // 1000
            
            # 检查冷却
            remaining_cd = self.player.get_remaining_cooldown(skill_name)
            
            # 显示技能信息
            if remaining_cd > 0:
                # 冷却中
                color = DARK_GRAY
                cd_text = f" ({remaining_cd//1000 + 1}s)"
            else:
                color = WHITE if self.player.current_mp >= mp_cost else RED
                cd_text = ""
                
            # 元素组合
            element_symbols = []
            for elem in elements:
                if elem == ELEMENT_FIRE:
                    element_symbols.append("[火]")
                elif elem == ELEMENT_ICE:
                    element_symbols.append("[冰]")
                elif elem == ELEMENT_THUNDER:
                    element_symbols.append("[雷]")
                    
            element_text = "+".join(element_symbols)
            
            draw_text(self.screen, f"{element_text} {skill_name}", 12, skill_list_x, skill_list_y + y_offset, color)
            draw_text(self.screen, f"  MP:{mp_cost} CD:{cooldown}s{cd_text}", 10, skill_list_x, skill_list_y + y_offset + 15, LIGHT_GRAY if color == WHITE else color)
            
            y_offset += 35
            
    def _render_pause(self):
        """渲染暂停界面"""
        # 半透明覆盖层
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(150)
        self.screen.blit(overlay, (0, 0))
        
        # 暂停文本
        draw_text(self.screen, "游戏暂停", 48, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50, WHITE, center=True)
        draw_text(self.screen, "按P或ESC继续游戏", 24, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20, YELLOW, center=True)
        
    def _render_game_over(self):
        """渲染游戏结束界面"""
        # 半透明覆盖层
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(180)
        self.screen.blit(overlay, (0, 0))
        
        # 游戏结束文本
        draw_text(self.screen, "游戏结束", 64, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80, RED, center=True)
        
        # 显示进度
        wave_text = f"到达波次: {self.wave_system.get_current_wave()}/{self.wave_system.get_max_waves()}"
        draw_text(self.screen, wave_text, 28, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, WHITE, center=True)
        
        # 重新开始提示
        draw_text(self.screen, "按空格或回车重新开始", 24, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60, YELLOW, center=True)
        
    def _render_victory(self):
        """渲染胜利界面"""
        # 半透明覆盖层
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(180)
        self.screen.blit(overlay, (0, 0))
        
        # 胜利文本
        draw_text(self.screen, "★ 胜利! ★", 72, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100, YELLOW, center=True)
        draw_text(self.screen, "恭喜你击败了所有敌人!", 32, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30, GREEN, center=True)
        
        # 完成所有波次
        draw_text(self.screen, f"完成全部 {self.wave_system.get_max_waves()} 波次!", 24, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30, WHITE, center=True)
        
        # 重新开始提示
        draw_text(self.screen, "按空格或回车再来一次", 24, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100, YELLOW, center=True)
        
    def _start_game(self):
        """开始游戏"""
        self.game_state = "playing"
        
        # 重置游戏对象
        self._init_game_objects()
        
        # 开始第一波
        self.wave_system.start_wave(1)
        
        print("游戏开始!")
        
    def _restart_game(self):
        """重新开始游戏"""
        self._start_game()
        
    def _quit_game(self):
        """退出游戏"""
        print("退出游戏...")
        pygame.quit()
        sys.exit()

def main():
    """主函数"""
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
