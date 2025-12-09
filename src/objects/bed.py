import pygame

class Bed:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.watered = False
        self.crop = None
    def update(self, dt):
        pass
    def render(self, window, crop_texture):
        rx = self.x*32
        ry = self.y*32
        pygame.draw.rect(window, (139,69,19),(rx,ry,32,32))
        if self.crop and crop_texture:
            window.blit(crop_texture, (rx,ry))
