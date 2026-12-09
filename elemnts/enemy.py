import pygame
import elemnts.settings as settings

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, size, img):
        super().__init__()
        self.image = pygame.image.load(img)
        self.image = pygame.transform.scale(self.image, (size, size))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.original_x = self.rect.x
        self.left_x = self.original_x - 50
        self.speed = 1

    def update(self):
        self.move()

    def move(self):
        self.rect.x += self.speed
        fliped_enemy = pygame.transform.flip(self.image, True, False)

        if self.rect.x <= self.left_x:
            self.image = fliped_enemy
            self.speed = 1
            self.rect.x = self.left_x

        elif self.rect.x >= self.original_x:
            self.image = fliped_enemy
            self.speed = -1
            self.rect.x = self.original_x
