import pygame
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


    def update(self):
        self.draw_map()

    def draw_sprites(self, screen):
        self.ground.draw(screen)
        self.wall.draw(screen)
        self.coins.draw(screen)
        self.enemy.draw(screen)
        self.player.draw(screen)

    def draw_map(self):
        for col in range(len(levels.map)):
            for row in range(len(levels.map[col])):
                if levels.map[col][row] == "0":
                    game_ground = ground.Ground(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE)
                    self.ground.add(game_ground)

                if levels.map[col][row] == "1":
                    game_wall = walls.Wall(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE)
                    self.wall.add(game_wall)

                if levels.map[col][row] == "p":
                    game_player = player.Player(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE)
                    self.player = game_player

                if levels.map[col][row] == "c":
                    game_coin = coins.Coin(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE)
                    self.coins.add(game_coin)

                if levels.map[col][row] == "e":
                    game_enemy = enemy.Enemy(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE)
                    self.enemy.add(game_enemy)

                if levels.map[col][row] == "x":
                    game_exit = exit.Exit(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE)
                    self.ground.add(game_exit)

                if levels.map[col][row] == "k":
                    game_key = key.Key(row * settings.SPRITE_SIZE, col * settings.SPRITE_SIZE, settings.SPRITE_SIZE)
                    self.ground.add(game_key)
