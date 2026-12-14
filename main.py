import pygame
pygame.init()
import elemnts.player as player
import elemnts.settings as settings
import elemnts.level as level

screen = pygame.display.set_mode((settings.w, settings.h))
clock = pygame.time.Clock()

lvl = level.Level()

run = True
pygame.mixer.music.load(settings.base_path / "music" / "music.ogg")
pygame.mixer.music.set_volume(0.2)
pygame.mixer.music.play(-1)
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                lvl = level.Level()
            if event.key == pygame.K_e:
                lvl.picking_up_bomb()
            if event.key == pygame.K_f:
                lvl.player.bomb_throw()
    
    lvl.update()

    screen.fill((0, 0, 0))
    lvl.draw_sprites(screen)
    lvl.display_text(screen)
    lvl.game_over(screen)
    lvl.game_end(screen)
    pygame.display.update()
    clock.tick(60)
pygame.quit()