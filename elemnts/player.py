import pygame

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, size, hp):
        super().__init__()
        self.image = pygame.Surface((size, size))
        self.image.fill((0, 0, 255))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.hp = hp
        self.player_coins = 0

        

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rect.x -= 5
        if keys[pygame.K_d]:
            self.rect.x += 5
        if keys[pygame.K_w]:
            self.rect.y -= 5
        if keys[pygame.K_s]:
            self.rect.y += 5

    def draw(self, screen):
        screen.blit(self.image, self.rect)