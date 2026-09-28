import pygame
pygame.init()
import elemnts.player as player
import elemnts.settings as settings
import elemnts.level as level

screen = pygame.display.set_mode((settings.w, settings.h))
clock = pygame.time.Clock()

lvl = level.Level() 
pl = player.Player(0, 0, settings.SPRITE_SIZE)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

    lvl.update()
    pl.update()

    pygame.display.update()
    screen.fill((0, 0, 0))
    lvl.draw_sprites(screen)
    clock.tick(60)
