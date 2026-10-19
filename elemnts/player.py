import pygame
import elemnts.settings as settings

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, hp, coin):
        super().__init__()
        self.image = settings.player_running_images[0]
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.hp = hp
        self.player_coins = coin
        self.index = 0
        

        

    def update(self):
        is_moving = False
        right = True
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rect.x -= 5
            is_moving = True
            right = False

        if keys[pygame.K_d]:
            self.rect.x += 5
            is_moving = True
            right = True

        if keys[pygame.K_w]:
            self.rect.y -= 5
            is_moving = True

        if keys[pygame.K_s]:
            self.rect.y += 5
            is_moving = True

        if is_moving and right:
            self.player_anim(settings.player_transformed_images)

        elif is_moving and not right:
            self.player_anim(settings.player_running_images)
        else:
            self.index = 0
            self.image = settings.player_running_images[0]

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    
    def player_anim(self, images):
        if self.index <= len(images) - 1 :
            self.image = images[int(self.index)]
            self.index += 0.1

        else:
            self.index = 0