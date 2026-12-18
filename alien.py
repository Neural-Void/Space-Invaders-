import pygame, random

class Alien(pygame.sprite.Sprite):
    def __init__(self, type, x, y):
        super().__init__()
        self.type = type
        path = f"Graphics/alien_{type}.png"
        self.image = pygame.image.load(path)
        self.rect = self.image.get_rect(topleft = (x,y))

    def update (self, direction):
        self.rect.x += direction

#MysteryShip sprite added as twist above main alien formation

class MysteryShip(pygame.sprite.Sprite):
    def __init__(self, screen_width, offset):
        super().__init__()
        self.screen_width = screen_width
        self.offset = offset
        self.image = pygame.image.load("Graphics/mystery.png")

        #Spawn at left edge (toward right) or right edge (toward left)

        x = random.choice([self.offset/2, self.screen_width + self.offset - self.image.get_width()])
        if x == self.offset/2:
            self.speed = 3
        else:
            self.speed = -3

        # place at y = 40 to fly across clear top lane above aliens

        self.rect = self.image.get_rect(topleft = (x, 40))

    def update(self):
        #move horizontally across screen and remove once past either edge
        
        self.rect.x += self.speed
        if self.rect.right > self.screen_width + self.offset/2:
            self.kill()
        elif self.rect.left < self.offset/2:
            self.kill()
