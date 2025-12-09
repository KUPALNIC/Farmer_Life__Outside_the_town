class Crop:
    def __init__(self, t):
        self.type = t
        self.growth = 0.0
    def update(self, dt):
        self.growth += dt
