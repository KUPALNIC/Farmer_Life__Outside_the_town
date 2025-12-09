import pygame

class Trader:
    def __init__(self, pos):
        self.position = pos
    def render(self, window, texture):
        if texture:
            rect = texture.get_rect()
            rect.center = (int(self.position[0]), int(self.position[1]))
            window.blit(texture, rect)
