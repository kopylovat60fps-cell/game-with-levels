import pygame
from pathlib import Path

SPRITE_SIZE = 50
w = 500
h = 500
base_path = Path(__file__).resolve().parent.parent
COIN_IMG = str(base_path / "img" / "coin.png")
DOOR_IMG = str(base_path / "img" / "door.png")
ENEMY_IMG = str(base_path / "img" / "enemy.png")
BOMB_IMG = str(base_path / "img" / "bomb.png")
WALL_IMG = str(base_path / "img" / "wall.png")
KEY_IMG = str(base_path / "img" / "key.png")
MEDKIT_IMG = str(base_path / "img" / "medkit.png")
EXIT_IMG = str(base_path / "img" / "exit_button.png")
PLAY_IMG = str(base_path / "img" / "play_button.png")

player_running_images = []
player_transformed_images = []
sky_images = []

for i in range(1, 4):
   image = pygame.image.load(f"{base_path}/img/sprites/player_running{i}.png")
   image = pygame.transform.scale(image, (SPRITE_SIZE, SPRITE_SIZE))
   image_flip = pygame.transform.flip(image, True, False)
   player_running_images.append(image)
   player_transformed_images.append(image_flip)

for i in range(1, 10):
   image = pygame.image.load(f"{base_path}/img/sky_{i}.png")
   sky_images.append(image)
