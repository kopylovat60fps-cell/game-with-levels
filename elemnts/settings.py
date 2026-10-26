import pygame

SPRITE_SIZE = 50
w = 500
h = 500
COIN_IMG = "C:\\Users\\kopyl\\Desktop\\game2\\img\\coin.png"
DOOR_IMG = "C:\\Users\\kopyl\\Desktop\\game2\\img\\door.png"
ENEMY_IMG = "C:\\Users\\kopyl\\Desktop\\game2\\img\\enemy.png"

player_running_images = []
player_transformed_images = []

for i in range(1, 4):
   image = pygame.image.load(f"C:\\Users\\kopyl\\Desktop\\game2\\img\\sprites\\player_running{i}.png")
   image = pygame.transform.scale(image, (SPRITE_SIZE, SPRITE_SIZE))
   image_flip = pygame.transform.flip(image, True, False)
   player_running_images.append(image)
   player_transformed_images.append(image_flip)


