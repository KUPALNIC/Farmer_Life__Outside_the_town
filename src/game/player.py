import pygame

class Player:
    def __init__(self, world):
        self.world = world
        self.position = [400.0,300.0]
        self.vx = 0
        self.vy = 0
        self.current_frame = 0.0
        self.facing_left = False
        try:
            self.forward = pygame.image.load("assets/textures/forward.png").convert_alpha()
            self.backward = pygame.image.load("assets/textures/backward.png").convert_alpha()
        except Exception:
            self.forward = pygame.Surface((32,32))
            self.forward.fill((255,0,0))
            self.backward = self.forward
        self.sprite = self.forward
        self.scale = 2.0
        self.hotbar = [None]*9
        self.selected_slot = 0
    def update(self, dt):
        speed = 100.0
        keys = pygame.key.get_pressed()
        move = [0,0]
        moving = False
        if keys[pygame.K_w]:
            move[1] -= speed*dt
            self.sprite = self.backward
            moving = True
        if keys[pygame.K_s]:
            move[1] += speed*dt
            self.sprite = self.forward
            moving = True
        if keys[pygame.K_a]:
            move[0] -= speed*dt
            self.sprite = self.forward
            self.facing_left = True
            moving = True
        if keys[pygame.K_d]:
            move[0] += speed*dt
            self.sprite = self.forward
            self.facing_left = False
            moving = True
        self.position[0] += move[0]
        self.position[1] += move[1]
    def render(self, surf):
        img = pygame.transform.scale(self.sprite, (int(32*self.scale), int(32*self.scale)))
        if self.facing_left:
            img = pygame.transform.flip(img, True, False)
        rect = img.get_rect(center=(int(self.position[0]), int(self.position[1])))
        surf.blit(img, rect)
    def get_position(self):
        return tuple(self.position)
    def get_selected_tool(self):
        return self.hotbar[self.selected_slot]
    def set_selected_slot(self, idx):
        self.selected_slot = idx
