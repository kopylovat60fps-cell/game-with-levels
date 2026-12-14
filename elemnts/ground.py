import pygame
import elemnts.settings as settings

class Ground(pygame.sprite.Sprite):
    def __init__(self, x, y, index):
        super().__init__()
        self.image = settings.sky_images[index]
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)