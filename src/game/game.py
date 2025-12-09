import pygame
class Game:
    def __init__(self):
        self.reset()
    def reset(self):
        self.player = pygame.Rect(900,500,60,80)
        self.color = (200,120,60)
        self.vx = 0
        self.vy = 0
        self.speed = 6
    def handle_input(self,e):
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_a or e.key == pygame.K_LEFT:
                self.vx = -self.speed
            if e.key == pygame.K_d or e.key == pygame.K_RIGHT:
                self.vx = self.speed
            if e.key == pygame.K_w or e.key == pygame.K_UP:
                self.vy = -self.speed
            if e.key == pygame.K_s or e.key == pygame.K_DOWN:
                self.vy = self.speed
        elif e.type == pygame.KEYUP:
            if e.key in (pygame.K_a, pygame.K_LEFT, pygame.K_d, pygame.K_RIGHT):
                self.vx = 0
            if e.key in (pygame.K_w, pygame.K_UP, pygame.K_s, pygame.K_DOWN):
                self.vy = 0
    def update(self):
        self.player.x += self.vx
        self.player.y += self.vy
        if self.player.x < 0: self.player.x = 0
        if self.player.y < 0: self.player.y = 0
    def render(self,surf):
        surf.fill((135,206,235))
        pygame.draw.rect(surf,self.color,self.player)
