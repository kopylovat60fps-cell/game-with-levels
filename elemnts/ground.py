import pygame

class Ground(pygame.sprite.Sprite):
    def __init__(self, x, y, size, img):
        super().__init__()
        self.image = pygame.image.load(img)
        self.image = pygame.transform.scale(self.image, (size, size))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)