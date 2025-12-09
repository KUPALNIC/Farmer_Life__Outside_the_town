import pygame
class Tree:
    def __init__(self, x,y):
        self.x = x
        self.y = y
    def render(self, window):
        pygame.draw.circle(window, (34,139,34), (self.x,self.y), 20)
