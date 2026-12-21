import pygame
import elemnts.settings as settings
import elemnts.music as music

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, hp, coin):
        super().__init__()
        self.image = settings.player_running_images[0]
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.hp = hp
        self.player_coins = coin
        self.index = 0
        self.x_speed = 5
        self.gravity = 0.5
        self.jump_speed = -11
        self.max_fall_speed = 10
        self.current_y = 0.0
        self.y = float(self.rect.y)
        self.is_ground = True
        self.right = True
        self.bomb_use = None
        self.bomb_amount = 0


    def update(self, walls):
        is_moving = False
        x = 0
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            x -= self.x_speed
            is_moving = True
            self.right = False

        if keys[pygame.K_d]:
            x += self.x_speed
            is_moving = True
            self.right = True

        if keys[pygame.K_SPACE] and self.is_ground:
            self.current_y = self.jump_speed
            self.is_ground = False
            music.play_sound("jump")

        self.rect.x += x

        for wall in pygame.sprite.spritecollide(self, walls, False):
            if x > 0:
                self.rect.right = wall.rect.left
            elif x < 0:
                self.rect.left = wall.rect.right

        self.current_y += self.gravity
        self.current_y = min(self.current_y, self.max_fall_speed)
        self.y += self.current_y
        self.rect.y = round(self.y)

        for wall in pygame.sprite.spritecollide(self, walls, False):
            if self.current_y > 0:
                self.rect.bottom = wall.rect.top
                self.current_y = 0
                self.is_ground = True
            elif self.current_y < 0:
                if self.rect.top < wall.rect.bottom:
                    self.rect.top = wall.rect.bottom
                    self.current_y = 0

            self.y = float(self.rect.y)
        

        if is_moving and self.right:
            self.player_anim(settings.player_transformed_images)

        elif is_moving and not self.right:
            self.player_anim(settings.player_running_images)
        else:
            self.index = 0
            self.image = settings.player_running_images[0]

            if self.right:
                self.image = settings.player_transformed_images[0]
            else:
                self.image = settings.player_running_images[0]

        self.update_bomb()

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    
    def player_anim(self, images):
        self.index = (self.index + 0.12) % len(images)
        self.image = images[int(self.index)]

    def update_bomb(self):
        if self.bomb_use is not None:
            self.bomb_use.rect.centerx = self.rect.centerx
            self.bomb_use.rect.bottom = self.rect.top

    def bomb_throw(self):
        if self.bomb_use is None:
            return
        music.play_sound("bomb_thrown")

        item = self.bomb_use
        item.state = "thrown"

        if self.right:
            item.speed_x = 5
        else:
            item.speed_x = -5

        item.speed_y = -10
        self.bomb_use = None
        # self.bomb_amount -= 1