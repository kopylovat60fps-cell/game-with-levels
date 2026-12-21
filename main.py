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

play_button = pygame.image.load(settings.PLAY_IMG)
play_button = pygame.transform.scale(play_button, (150, 75))
play_button_rect = play_button.get_rect(center=(settings.w // 2, settings.h // 2))

exit_button = pygame.image.load(settings.EXIT_IMG)
exit_button = pygame.transform.scale(exit_button, (150, 75))
exit_button_rect = exit_button.get_rect(center=(settings.w // 2, settings.h // 2 + 100))

in_menu = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN and not in_menu:
            if event.key == pygame.K_r:
                lvl = level.Level()
            if event.key == pygame.K_e:
                lvl.picking_up_bomb()
            if event.key == pygame.K_f:
                lvl.player.bomb_throw()
            if event.key == pygame.K_ESCAPE:
                in_menu = True

        if event.type == pygame.MOUSEBUTTONDOWN and in_menu:
            if event.button == 1:
                mouse_pos = pygame.mouse.get_pos()
                if play_button_rect.collidepoint(mouse_pos):
                    lvl = level.Level()
                    in_menu = False
                elif exit_button_rect.collidepoint(mouse_pos):
                    run = False

    if in_menu:
        screen.fill((0, 0, 0))
        screen.blit(exit_button, exit_button_rect)
        screen.blit(play_button, play_button_rect)

    if in_menu == False:
        lvl.update()
        lvl.draw_sprites(screen)
        lvl.display_text(screen)
        lvl.game_lose(screen)
        lvl.game_win(screen)
    pygame.display.update()
    clock.tick(60)
pygame.quit()