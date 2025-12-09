import pygame
class MainMenu:
    def __init__(self,font,bg,screen):
        self.font = font
        self.bg = pygame.transform.scale(bg, screen.get_size())
        self.screen = screen
        self.visible = False
        self.cb_new = None
        self.cb_exit = None
        w,h = screen.get_size()
        self.btn_new = pygame.Rect(w//2-200,h//2-60,400,80)
        self.btn_exit = pygame.Rect(w//2-200,h//2+40,400,80)
    def set_callbacks(self,on_new,on_exit):
        self.cb_new = on_new
        self.cb_exit = on_exit
    def show(self):
        self.visible = True
    def hide(self):
        self.visible = False
    def handle_event(self,e):
        if not self.visible: return
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            pos = e.pos
            if self.btn_new.collidepoint(pos) and self.cb_new:
                self.cb_new()
            if self.btn_exit.collidepoint(pos) and self.cb_exit:
                self.cb_exit()
    def render(self):
        if not self.visible: return
        self.screen.blit(self.bg,(0,0))
        txt1 = self.font.render("New Game", True, (255,255,255))
        txt2 = self.font.render("Exit", True, (255,255,255))
        pygame.draw.rect(self.screen,(0,0,0),self.btn_new)
        pygame.draw.rect(self.screen,(0,0,0),self.btn_exit)
        self.screen.blit(txt1, (self.btn_new.x+40,self.btn_new.y+15))
        self.screen.blit(txt2, (self.btn_exit.x+160,self.btn_exit.y+15))
