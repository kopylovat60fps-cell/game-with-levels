import pygame
pygame.init()
import elemnts.player as player
import elemnts.settings as settings
import elemnts.level as level

screen = pygame.display.set_mode((settings.w, settings.h))
clock = pygame.time.Clock()

lvl = level.Level() 

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    
    lvl.update()

    screen.fill((0, 0, 0))
    lvl.draw_sprites(screen)
    lvl.display_text(screen)
    lvl.game_over(screen)
    pygame.display.update()
    clock.tick(60)
pygame.quit()