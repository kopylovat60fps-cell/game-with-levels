import pygame

class Bomb(pygame.sprite.Sprite):
    def __init__(self, x, y, size):
        super().__init__()
        self.image = pygame.Surface((size, size))
        self.image.fill((0, 0, 0))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.state = "idle"
        self.speed_x = 0
        self.speed_y = 0
        self.gravity = 0.4

    def update(self):
        if self.state != "thrown":
            return
        self.rect.x += self.speed_x
        self.rect.y += int(self.speed_y)
        self.speed_y += self.gravity