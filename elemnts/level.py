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
import elemnts.medkit as medkit
import elemnts.bomb as bomb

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
        self.medkit = pygame.sprite.Group()
        self.bomb = pygame.sprite.Group()

        self.player_bombs = 0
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
        self.player.update(self.wall)
        self.coins.update()
        self.boudaries()
        self.medkit_use()
        self.bomb_use()
        self.bomb.update()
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
        self.medkit.draw(screen)
        self.bomb.draw(screen)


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

                if map[col][row] == "m":
                    game_medkit = medkit.Medkit(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE)
                    self.medkit.add(game_medkit)

                if map[col][row] == "b":
                    game_bomb = bomb.Bomb(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE)
                    self.bomb.add(game_bomb)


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
            self.medkit.empty()
            self.bomb.empty()
            self.draw_map(random.choice(self.game_maps))

    def game_over(self, screen):
        if self.level_hp <= 0:
            screen.fill((0, 0, 0))
            font = pygame.font.SysFont(None, 72)
            text = font.render("Game Over", True, (255, 0, 0))
            screen.blit(text, (125, 250))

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

    def boudaries(self):
        if self.player.rect.x < 0:
            self.player.rect.x = 1
        elif self.player.rect.x > 450:
            self.player.rect.x = 450

    def medkit_use(self):
        medkit_collide = pygame.sprite.spritecollide(self.player, self.medkit, True)
        if medkit_collide:
            self.medkit.remove(medkit_collide)
            if self.level_hp < 100:
                self.level_hp += 10

    def bomb_use(self):
        keys = pygame.key.get_pressed()
        bomb_collide = pygame.sprite.spritecollide(self.player, self.bomb, False)
        if bomb_collide and keys[pygame.K_e]:
            self.player_bombs += 1
            self.bomb.remove(bomb_collide)

    def picking_up_bomb(self):
        if self.player.bomb_use is not None:
            return

        for item in self.bomb:
            if item.state == "idle" and self.player.rect.colliderect(item.rect):
                self.player.bomb_use = item
                item.state = "picked_up"
                break
        

        # if keys[pygame.K_f] and self.player_bombs > 0:
        #     self.player_bombs -= 1
        #     for i in range(len(self.enemy.sprites())):
        #         self.enemy.remove(self.enemy.sprites()[i])
        #         self.enemies_defeated += 1