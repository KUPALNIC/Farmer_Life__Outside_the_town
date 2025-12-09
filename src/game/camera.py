import pygame

class Camera:
    def __init__(self):
        self.zoom = 1.0
        self.target_zoom = 1.0
        self.zoom_speed = 2.0
        self.min_zoom = 0.5
        self.max_zoom = 5.0
        self.offset_x = 0
        self.offset_y = 0
    def handle_input(self, event):
        if event.type == pygame.MOUSEWHEEL:
            if event.y>0:
                self.target_zoom *= 0.9
            else:
                self.target_zoom *= 1.1
            self.target_zoom = max(self.min_zoom, min(self.max_zoom, self.target_zoom))
    def update(self, dt, target_pos):
        if self.zoom != self.target_zoom:
            change = self.zoom_speed*dt
            if self.zoom < self.target_zoom:
                self.zoom = min(self.zoom+change, self.target_zoom)
            else:
                self.zoom = max(self.zoom-change, self.target_zoom)
        tx,ty = target_pos
        self.offset_x = int(tx - 960)
        self.offset_y = int(ty - 540)
    def apply(self, window):
        surf = window
        return surf
