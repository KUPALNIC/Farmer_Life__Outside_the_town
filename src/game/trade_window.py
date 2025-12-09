import pygame
from ..ui.inventory import Inventory
from ..game import TradeWindow

class TradeWindow:
    def __init__(self):
        self.open_flag = False
        self.selected = 0
        self.mode = 0
        self.notify = None
    def set_notify_callback(self, cb):
        self.notify = cb
    def open(self):
        self.open_flag = True
    def close(self):
        self.open_flag = False
    def is_open(self):
        return self.open_flag
    def handle_input(self, event, inventory):
        if not self.open_flag: return
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q: self.close()
            if event.key == pygame.K_UP and self.selected>0: self.selected -= 1
            if event.key == pygame.K_DOWN and self.selected<3: self.selected += 1
            if event.key == pygame.K_TAB: self.mode = 1-self.mode
            if event.key == pygame.K_RETURN:
                t = self.selected
                if self.mode==0:
                    price = [3,4,5,6][t]
                    if inventory.get_coins()>=price:
                        inventory.spend_coins(price)
                        inventory.add_crop(t+1,1)
                    else:
                        if self.notify: self.notify("Not enough coins")
                else:
                    price = [2,3,4,5][t]
                    if inventory.get_crop_count(t+1)>0:
                        inventory.remove_crop(t+1,1)
                        inventory.add_coins(price)
    def render(self, window, inventory, crop_texture, font):
        if not self.open_flag: return
        w,h = window.get_size()
        bg = pygame.Surface((340,220))
        bg.fill((30,30,30))
        window.blit(bg, (w//2-170, h//2-110))
        crop_names = ["Wheat","Carrot","Potato","Tomato"]
        for i in range(4):
            y = h//2-80 + i*42
            color = (255,255,0) if i==self.selected else (255,255,255)
            txt = font.render(crop_names[i], True, color)
            window.blit(txt, (w//2-120, y))
            if crop_texture:
                icon = crop_texture.subsurface((0,i*32,32,32))
                icon = pygame.transform.scale(icon,(int(32*0.7),int(32*0.7)))
                window.blit(icon,(w//2-150, y-6))
