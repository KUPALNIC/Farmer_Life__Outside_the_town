import pygame
class PauseMenu:
    def __init__(self,font,screen):
        self.font = font
        self.screen = screen
        self.visible = False
        w,h = screen.get_size()
        self.btn_resume = pygame.Rect(w//2-200,h//2-140,400,80)
        self.btn_main = pygame.Rect(w//2-200,h//2-40,400,80)
        self.btn_exit = pygame.Rect(w//2-200,h//2+60,400,80)
        self.cb_resume = None
        self.cb_main = None
        self.cb_exit = None
    def set_callbacks(self,on_resume,on_main,on_exit):
        self.cb_resume = on_resume
        self.cb_main = on_main
        self.cb_exit = on_exit
    def show(self):
        self.visible = True
    def hide(self):
        self.visible = False
    def handle_event(self,e):
        if not self.visible: return
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            pos = e.pos
            if self.btn_resume.collidepoint(pos) and self.cb_resume:
                self.cb_resume()
            if self.btn_main.collidepoint(pos) and self.cb_main:
                self.cb_main()
            if self.btn_exit.collidepoint(pos) and self.cb_exit:
                self.cb_exit()
    def render(self):
        if not self.visible: return
        s = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        s.fill((0,0,0,150))
        self.screen.blit(s,(0,0))
        txt1 = self.font.render("Resume", True, (255,255,255))
        txt2 = self.font.render("Main Menu", True, (255,255,255))
        txt3 = self.font.render("Exit", True, (255,255,255))
        pygame.draw.rect(self.screen,(50,50,50),self.btn_resume)
        pygame.draw.rect(self.screen,(50,50,50),self.btn_main)
        pygame.draw.rect(self.screen,(50,50,50),self.btn_exit)
        self.screen.blit(txt1,(self.btn_resume.x+110,self.btn_resume.y+15))
        self.screen.blit(txt2,(self.btn_main.x+90,self.btn_main.y+15))
        self.screen.blit(txt3,(self.btn_exit.x+160,self.btn_exit.y+15))
