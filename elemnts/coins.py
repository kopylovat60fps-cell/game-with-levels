import pygame

class Coin(pygame.sprite.Sprite):
    def __init__(self, x, y, size, img):
        super().__init__()
        self.image = pygame.image.load(img)
        self.image = pygame.transform.scale(self.image, (size, size))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.max_height = self.rect.y - 50
        self.orginal_y = self.rect.y
        self.is_max_hieght = False

    def update(self):
        self.up_down_anim(1)

    def up_down_anim(self, speed):
        if self.rect.y == self.max_height:
            self.is_max_hieght = True
        elif self.rect.y == self.orginal_y:
            self.is_max_hieght = False
        
        if self.rect.y > self.max_height and not self.is_max_hieght:
            self.rect.y -= speed
        elif self.rect.y < self.orginal_y and self.is_max_hieght:
            self.rect.y += speed
