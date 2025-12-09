import pygame
import random
from ..objects.bed import Bed

class World:
    world_size = 100
    cell_size = 32
    def __init__(self):
        self.tiles = [[0]*self.world_size for _ in range(self.world_size)]
        self.bed_grid = [[None]*self.world_size for _ in range(self.world_size)]
        self.biome_opened = [[False]*self.world_size for _ in range(self.world_size)]
        try:
            self.tileset = pygame.image.load("assets/textures/floortileset.png").convert()
            self.bed_texture = pygame.image.load("assets/textures/bed.jpg").convert()
            self.house_texture = pygame.image.load("assets/textures/House.png").convert_alpha()
        except Exception:
            self.tileset = None
            self.bed_texture = None
            self.house_texture = None
        half = self.world_size//2
        self.generate_biome(0,0,half,half,0)
        self.generate_biome(0,half,half,half,1)
        self.generate_biome(half,half,half,half,2)
        self.generate_biome(half,0,half,half,3)
    def update(self, dt):
        pass
    def render(self, window):
        w,h = window.get_size()
        cols = w//self.cell_size + 2
        rows = h//self.cell_size + 2
        for y in range(rows):
            for x in range(cols):
                rx = x*self.cell_size
                ry = y*self.cell_size
                pygame.draw.rect(window, (100,180,100), (rx,ry,self.cell_size,self.cell_size))
    def get_cell_size(self):
        return self.cell_size
    def remove_bed(self, x, y):
        if 0<=x<self.world_size and 0<=y<self.world_size:
            self.bed_grid[y][x] = None
    def create_bed(self, x, y):
        if 0<=x<self.world_size and 0<=y<self.world_size:
            self.bed_grid[y][x] = Bed(x,y)
    def get_bed_at(self, x, y):
        if 0<=x<self.world_size and 0<=y<self.world_size:
            return self.bed_grid[y][x]
        return None
    def update_beds(self, dt):
        for r in range(self.world_size):
            for c in range(self.world_size):
                b = self.bed_grid[r][c]
                if b: b.update(dt)
    def render_beds(self, window, crop_texture):
        for r in range(self.world_size):
            for c in range(self.world_size):
                b = self.bed_grid[r][c]
                if b:
                    bx = c*self.cell_size
                    by = r*self.cell_size
                    b.render(window, crop_texture)
    def generate_biome(self, sx, sy, w, h, biome):
        for y in range(sy, sy+h):
            for x in range(sx, sx+w):
                self.tiles[y][x] = biome
                self.biome_opened[y][x] = (biome==0)
