import pygame
pygame.init()

w = 500
h = 500

screen = pygame.display.set_mode((w, h))
clock = pygame.time.Clock()

map = ["0000000000",
       "0000001000",
       "0000000000",
       "0011100000",
       "0000001000",
       "0000000000",
       "0001100000",
       "0000000000",
       "0000010000",
       "0000000000"
       ]

def draw_map(screen):
    for col in range(len(map)):
        for row in range(len(map[col])):
            if map[col][row] == "0":
                pygame.draw.rect(screen, (0, 255, 0), (row * 50, col * 50, 50, 50))
            if map[col][row] == "1":
                pygame.draw.rect(screen, (255, 0, 0), (row * 50, col * 50, 50, 50))

x = 50
y = 50

def player(x, y):
    pygame.draw.rect(screen, (0, 0, 255), (x, y, 50, 50))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        x -= 2
    if keys[pygame.K_d]:
        x += 2
    if keys[pygame.K_w]:
        y -= 2
    if keys[pygame.K_s]:
        y += 2

draw_map(screen)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    player(x, y)

    # draw_map(screen)

    pygame.display.update()
    clock.tick(60)
