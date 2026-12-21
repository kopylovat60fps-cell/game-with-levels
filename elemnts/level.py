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
import elemnts.music as music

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
        self.bombs = pygame.sprite.Group()

        self.enemies_defeated = 0
        self.level_cleared = 0
        self.medkit_picked_up = 0
        self.level_coins = 0
        self.level_hp = 100
        self.has_key = False
        self.game_maps = [levels.map, levels.map2, levels.map3, levels.map4, levels.map5]
        self.game_end = False

        self.draw_map(random.choice(self.game_maps))

    def update(self):
        if self.game_end:
            return
        if self.level_hp <= 0:
            return
        self.coin_collide()
        self.enemy_collide()
        self.key_collide()
        self.player.update(self.wall)
        self.coins.update()
        self.enemy.update()
        self.boudaries()
        self.medkit_use()
        self.bombs.update()
        self.bomb_colision()
        self.bomb_wall_collision()
        if self.enemies_defeated >= 25:
            self.game_end = True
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
        self.bombs.draw(screen)


    def draw_map(self, map):
        for row in range(len(map)):
            for col in range(len(map[row])):
                if map[row][col] != "1":
                    game_ground = ground.Ground(col * settings.SPRITE_SIZE, row * settings.SPRITE_SIZE,  row)
                    self.ground.add(game_ground)

                if map[row][col] == "1":
                    game_wall = walls.Wall(col * settings.SPRITE_SIZE, row * settings.SPRITE_SIZE, settings.SPRITE_SIZE, settings.WALL_IMG)
                    self.wall.add(game_wall)

                if map[row][col] == "p":
                    game_player = player.Player(col * settings.SPRITE_SIZE, row * settings.SPRITE_SIZE, self.level_hp, self.level_coins)
                    self.player = game_player

                if map[row][col] == "c":
                    game_coin = coins.Coin(col * settings.SPRITE_SIZE, row * settings.SPRITE_SIZE, settings.SPRITE_SIZE, settings.COIN_IMG)
                    self.coins.add(game_coin)

                if map[row][col] == "e":
                    game_enemy = enemy.Enemy(col * settings.SPRITE_SIZE, row * settings.SPRITE_SIZE, settings.SPRITE_SIZE, settings.ENEMY_IMG)
                    self.enemy.add(game_enemy)

                if map[row][col] == "x":
                    game_exit = exit.Exit(col * settings.SPRITE_SIZE, row * settings.SPRITE_SIZE, settings.SPRITE_SIZE, settings.DOOR_IMG)
                    self.exit.add(game_exit)

                if map[row][col] == "k":
                    game_key = key.Key(col * settings.SPRITE_SIZE, row * settings.SPRITE_SIZE, settings.SPRITE_SIZE, settings.KEY_IMG)
                    self.key.add(game_key)

                if map[row][col] == "m":
                    game_medkit = medkit.Medkit(col * settings.SPRITE_SIZE, row * settings.SPRITE_SIZE, settings.SPRITE_SIZE, settings.MEDKIT_IMG)
                    self.medkit.add(game_medkit)

                if map[row][col] == "b":
                    game_bomb = bomb.Bomb(col * settings.SPRITE_SIZE, row * settings.SPRITE_SIZE, settings.SPRITE_SIZE, settings.BOMB_IMG)
                    self.bombs.add(game_bomb)


    def coin_collide(self):
        collided_coins = pygame.sprite.spritecollide(self.player, self.coins, True)
        if collided_coins:
            self.coins.remove(collided_coins)
            self.level_coins += len(collided_coins)
            music.play_sound("coin")

    def enemy_collide(self):
        collided_enemies = pygame.sprite.spritecollide(self.player, self.enemy, True)
        if collided_enemies:
            self.enemy.remove(collided_enemies)
            music.play_sound("hurt")
            self.enemies_defeated += len(collided_enemies)
            self.level_hp -= 10


    def exit_collide(self):
        collided_exit = pygame.sprite.spritecollide(self.player, self.exit, False)
        if collided_exit and self.has_key:
            music.play_sound("next_level")
            self.has_key = False
            self.ground.empty()
            self.wall.empty()
            self.coins.empty()
            self.enemy.empty()
            self.exit.empty()
            self.key.empty()
            self.medkit.empty()
            self.bombs.empty()
            self.draw_map(random.choice(self.game_maps))
            self.level_cleared += 1

    def game_lose(self, screen):
        if self.level_hp <= 0:
            screen.fill((0, 0, 0))
            font = pygame.font.SysFont(None, 24)
            text = font.render("You lose!, press esc to return to menu, or r to restart", True, (255, 0, 0))
            text2 = font.render(f"Medkits used: {self.medkit_picked_up}", True, (255, 255, 255))
            text3 = font.render(f"Levels Cleared: {self.level_cleared}", True, (255, 255, 255))
            screen.blit(text, (70, 250))
            screen.blit(text2, (70, 280))
            screen.blit(text3, (70, 310))

    def key_collide(self):
        key_collide = pygame.sprite.spritecollide(self.player, self.key, True)
        if key_collide:
            self.has_key = True
            music.play_sound("key")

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
            music.play_sound("medkit")
            self.medkit.remove(medkit_collide)
            self.level_hp += 20
            if self.level_hp > 100:
                self.level_hp = 100
            self.medkit_picked_up += 1
                

    def picking_up_bomb(self):
        if self.player.bomb_use is not None:
            return

        for item in self.bombs:
            if item.state == "idle" and self.player.rect.colliderect(item.rect):
                music.play_sound("bomb_pickup")
                self.player.bomb_use = item
                item.state = "picked_up"
                break 

    def bomb_colision(self):
        for bomb in self.bombs:
            if bomb.state == "thrown":
                for enemy in self.enemy:
                    if bomb.rect.colliderect(enemy.rect):
                        music.play_sound("explosion")
                        self.enemy.remove(enemy)
                        self.bombs.remove(bomb)
                        self.enemies_defeated += 1
                        self.player_bomb_use = None

    def bomb_wall_collision(self):
        wall_collide = pygame.sprite.groupcollide(self.bombs, self.wall, False, False)
        for bomb in self.bombs:
            if bomb.state == "thrown":
                if bomb.rect.x < 0 or bomb.rect.x > 500 or bomb.rect.y < 0 or bomb.rect.y > 400:
                    self.bombs.remove(bomb)
                    music.play_sound("explosion")
                if wall_collide:
                    self.bombs.remove(bomb)
                    self.player.bomb_use = None
                    music.play_sound("explosion")

    def game_win(self, screen):
        if self.enemies_defeated >= 25:
            screen.fill((0, 0, 0))
            font = pygame.font.SysFont(None, 24)
            text = font.render("You win! press esc to return to menu, or r to restart", True, (255, 0, 0))
            text2 = font.render(f"Medkits used: {self.medkit_picked_up}", True, (255, 255, 255))
            text3 = font.render(f"Levels Cleared: {self.level_cleared}", True, (255, 255, 255))
            screen.blit(text, (70, 250))
            screen.blit(text2, (70, 280))
            screen.blit(text3, (70, 310))