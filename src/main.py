import pygame
from enum import Enum
from game.game import Game
from ui.main_menu import MainMenu
from ui.pause_menu import PauseMenu

class GameState(Enum):
    MainMenu = 1
    Playing = 2
    Paused = 3
    Exit = 4

def main():
    pygame.init()
    screen = pygame.display.set_mode((1920,1080))
    clock = pygame.time.Clock()
    font = pygame.font.Font("assets/fonts/Cherry_Bomb_One/CherryBombOne-Regular.ttf", 48)
    main_bg = pygame.image.load("assets/textures/sky.png").convert()
    state = GameState.MainMenu
    game = Game()
    main_menu = MainMenu(font, main_bg, screen)
    pause_menu = PauseMenu(font, screen)

    def on_new():
        game.reset()
        nonlocal state
        state = GameState.Playing
        main_menu.hide()

    def on_exit():
        nonlocal state
        state = GameState.Exit

    def on_resume():
        nonlocal state
        state = GameState.Playing
        pause_menu.hide()

    def on_mainmenu():
        nonlocal state
        state = GameState.MainMenu
        pause_menu.hide()
        main_menu.show()

    main_menu.set_callbacks(on_new, on_exit)
    pause_menu.set_callbacks(on_resume, on_mainmenu, on_exit)
    main_menu.show()

    running = True
    while running and state != GameState.Exit:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
            else:
                if state == GameState.MainMenu:
                    main_menu.handle_event(e)
                elif state == GameState.Playing:
                    if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                        state = GameState.Paused
                        pause_menu.show()
                    else:
                        game.handle_input(e)
                elif state == GameState.Paused:
                    pause_menu.handle_event(e)

        screen.fill((0,0,0))
        if state == GameState.MainMenu:
            main_menu.render()
        elif state == GameState.Playing:
            game.update()
            game.render(screen)
        elif state == GameState.Paused:
            game.render(screen)
            pause_menu.render()
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
