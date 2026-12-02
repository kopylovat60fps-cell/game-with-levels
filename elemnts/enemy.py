import pygame

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, size, img):
        super().__init__()
        self.image = pygame.image.load(img)
        self.image = pygame.transform.scale(self.image, (size, size))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.original_x = self.rect.x
        self.max_x = self.original_x - 25
        self.is_max_x = False

    def update(self):
        self.move()

    def move(self):
        speed = 0.5
        if self.rect.x == self.max_x:
            self.is_max_x = True
        elif self.rect.x == self.original_x:
            self.is_max_x = False

        if self.rect.x > self.max_x and not self.is_max_x:
            self.rect.x -= speed
            print("work")
        elif self.rect.x < self.original_x and self.is_max_x:
            self.rect.x += speed
            print("woirk2")

        # print(self.rect.x,"x")
        # print(self.max_x,"x_max")
        # print(self.is_max_x,"is_max_x")
        # print(self.original_x,"original_x")




        