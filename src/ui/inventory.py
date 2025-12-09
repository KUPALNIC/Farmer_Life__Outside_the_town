class Inventory:
    def __init__(self, slots, size, pos):
        self.slots = slots
        self.size = size
        self.pos = pos
        self.coins = 0
        self.crops = {}
    def handle_input(self, event):
        pass
    def get_coins(self):
        return self.coins
    def add_coins(self, v):
        self.coins += v
    def spend_coins(self, v):
        self.coins -= v
    def add_crop(self, t, cnt):
        self.crops[t] = self.crops.get(t,0)+cnt
    def remove_crop(self, t, cnt):
        if self.crops.get(t,0)>=cnt:
            self.crops[t] -= cnt
    def get_crop_count(self, t):
        return self.crops.get(t,0)
