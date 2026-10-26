import pygame
import random
import elemnts.settings as settings
import elemnts.player as player
import elemnts.levels as levels
import elemnts.ground as ground
import elemnts.walls as walls
import elemnts.coins as coins
import elemnts.enemy as enemy
import elemnts.exit as exit
import elemnts.key as key

class Level():
    def __init__(self):
        self.map = None
        self.player = None
        self.ground = pygame.sprite.Group()
        self.wall = pygame.sprite.Group()
        self.coins = pygame.sprite.Group()
        self.enemy = pygame.sprite.Group()
        self.exit = pygame.sprite.Group()
        self.player_img = pygame.sprite.Group()
        self.key = pygame.sprite.Group()


        self.enemies_defeated = 0
        self.level_coins = 0
        self.level_hp = 100
        self.has_key = False
        self.game_maps = [levels.map, levels.map2, levels.map3, levels.map4, levels.map5]

        self.draw_map(random.choice(self.game_maps))

    def update(self):
        if self.level_hp <= 0:
            return
        self.coin_collide()
        self.enemy_collide()
        self.key_collide()
        self.wall_collide()
        if self.level_hp <= 0:
            return
        self.exit_collide()

        
        

    def draw_sprites(self, screen):
        self.ground.draw(screen)
        self.wall.draw(screen)
        self.coins.draw(screen)
        self.enemy.draw(screen)
        self.key.draw(screen)
        self.exit.draw(screen)
        self.player.draw(screen)


    def draw_map(self, map):
        for col in range(len(map)):
            for row in range(len(map[col])):
                if map[col][row] != "1":
                    game_ground = ground.Ground(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE)
                    self.ground.add(game_ground)

                if map[col][row] == "1":
                    game_wall = walls.Wall(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE)
                    self.wall.add(game_wall)

                if map[col][row] == "p":
                    game_player = player.Player(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, self.level_hp, self.level_coins)
                    self.player = game_player

                if map[col][row] == "c":
                    game_coin = coins.Coin(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE, settings.COIN_IMG)
                    self.coins.add(game_coin)

                if map[col][row] == "e":
                    game_enemy = enemy.Enemy(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE, settings.ENEMY_IMG)
                    self.enemy.add(game_enemy)

                if map[col][row] == "x":
                    game_exit = exit.Exit(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE, settings.DOOR_IMG)
                    self.exit.add(game_exit)

                if map[col][row] == "k":
                    game_key = key.Key(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE)
                    self.key.add(game_key)


    def coin_collide(self):
        collided_coins = pygame.sprite.spritecollide(self.player, self.coins, True)
        if collided_coins:
            self.coins.remove(collided_coins)
            self.level_coins += len(collided_coins)

    def enemy_collide(self):
        collided_enemies = pygame.sprite.spritecollide(self.player, self.enemy, True)
        if collided_enemies:
            self.enemy.remove(collided_enemies)
            self.enemies_defeated += len(collided_enemies)
            self.level_hp -= 10 


    def exit_collide(self):
        collided_exit = pygame.sprite.spritecollide(self.player, self.exit, False)
        if collided_exit and self.has_key:
            self.has_key = False
            self.ground.empty()
            self.wall.empty()
            self.coins.empty()
            self.enemy.empty()
            self.exit.empty()
            self.key.empty()
            self.draw_map(random.choice(self.game_maps))

    def game_over(self, screen):
        if self.level_hp <= 0:
            screen.fill((0, 0, 0))
            font = pygame.font.SysFont(None, 72)
            text = font.render("Game Over", True, (255, 0, 0))
            screen.blit(text, (125, 250))

    def wall_collide(self):
        old_position = self.player.rect.topleft
        self.player.update()
        if pygame.sprite.spritecollideany(self.player, self.wall):
            self.player.rect.topleft = old_position
            print("collision was detected")
            print(old_position, self.player.rect.topleft)

    def key_collide(self):
        key_collide = pygame.sprite.spritecollide(self.player, self.key, True)
        if key_collide:
            self.has_key = True

    def display_text(self, screen):
        font = pygame.font.SysFont(None, 36)
        text = font.render(f"Coins: {self.level_coins}", True, (255, 255, 255))
        text2 = font.render(f"Enemies Defeated: {self.enemies_defeated}", True, (255, 255, 255))
        text3 = font.render(f"HP: {self.level_hp}", True, (255, 255, 255))
        screen.blit(text2, (0, 40))
        screen.blit(text, (0, 0))
        screen.blit(text3, (0, 60))
