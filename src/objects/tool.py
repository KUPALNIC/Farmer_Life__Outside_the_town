import pygame
class Tool:
    class Type:
        Axe = 0
        Hoe = 1
        WateringCan = 2
    def __init__(self, t, texture=None, rect=None):
        self.type = t
        self.texture = texture
        self.rect = rect
