import pygame

class Medkit(pygame.sprite.Sprite):
    def __init__(self, x, y, size):
        super().__init__()
        # self.image = pygame.image.load(img)
        # self.image = pygame.transform.scale(self.image, (size, size))
        self.image = pygame.Surface((size, size))
        self.image.fill((200, 255, 0))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)