import pygame
import math
import time
from .player import Player
from .camera import Camera
from .world import World
from .trader import Trader
from .trade_window import TradeWindow
from ..ui.inventory import Inventory

class Game:
    def __init__(self):
        self.font = None
        self.trader_texture = None
        self.coin_texture = None
        self.crop_texture = None
        self.inventory = None
        self.world = None
        self.player = None
        self.camera = None
        self.trader = None
        self.trade_window = None
        self.notification_text = ""
        self.notification_time = 0
        self.trader_phrase = ""
        self.trader_phrase_time = 0
        self.is_removing = False
        self.remove_grid_x = -1
        self.remove_grid_y = -1
        self.reset()
    def reset(self):
        pygame.font.init()
        try:
            self.font = pygame.font.Font("assets/fonts/Delius/Delius-Regular.ttf", 18)
        except Exception:
            self.font = pygame.font.SysFont(None, 18)
        self.trader_texture = pygame.image.load("assets/textures/trader.png").convert_alpha() if pygame.image.get_extended() else None
        self.coin_texture = pygame.image.load("assets/textures/coin.png").convert_alpha() if pygame.image.get_extended() else None
        self.crop_texture = pygame.image.load("assets/textures/crop.png").convert_alpha() if pygame.image.get_extended() else None
        self.inventory = Inventory(9, 64.0, (650,1000))
        self.world = World()
        self.player = Player(self.world)
        self.camera = Camera()
        self.trader = Trader((80,80))
        self.trade_window = TradeWindow()
        self.trade_window.set_notify_callback(lambda msg: self.notify_user(msg))
        self.notification_text = ""
        self.trader_phrase = ""
    def notify_user(self, text):
        self.notification_text = text
        self.notification_time = pygame.time.get_ticks()
    def show_trader_phrase(self, phrase, duration):
        self.trader_phrase = phrase
        self.trader_phrase_time = pygame.time.get_ticks()
        self.trader_phrase_duration = duration*1000
    def handle_input(self, event, window):
        if not self.player or not self.camera: return
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 3:
                mx,my = event.pos
                world_x = mx + self.camera.offset_x
                world_y = my + self.camera.offset_y
                cell = int(world_x)//self.world.get_cell_size()
                celly = int(world_y)//self.world.get_cell_size()
                self.remove_grid_x = cell
                self.remove_grid_y = celly
                self.is_removing = True
                self.world.remove_bed(cell, celly)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e:
                p = self.player.get_position()
                t = self.trader.position
                dist = math.hypot(p[0]-t[0], p[1]-t[1])
                if dist < 90 and not self.trade_window.is_open():
                    self.trade_window.open()
                    self.show_trader_phrase("Best deals in the village!", 2.0)
        self.trade_window.handle_input(event, self.inventory)
        self.camera.handle_input(event)
        self.inventory.handle_input(event)
    def update(self):
        dt = 1/60.0
        self.player.update(dt)
        self.world.update(dt)
        self.camera.update(dt, self.player.get_position())
        if self.trader_phrase:
            now = pygame.time.get_ticks()
            if now - self.trader_phrase_time > getattr(self, 'trader_phrase_duration', 0):
                self.trader_phrase = ""
    def render(self, window):
        self.camera.apply(window)
        self.world.render(window)
        self.trader.render(window, self.trader_texture)
        self.player.render(window)
        self.world.render_beds(window, self.crop_texture)
        if self.trade_window.is_open():
            self.trade_window.render(window, self.inventory, self.crop_texture, self.font)
        if self.notification_text:
            if pygame.time.get_ticks() - self.notification_time < 3000:
                txt = self.font.render(self.notification_text, True, (255,255,255))
                window.blit(txt, (20,20))
