import pygame

from constants import *
from logger import log_state

from player import Player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH} \nScreen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt: float = 0.0

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")

        plr = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        plr.draw(screen)

        print(dt)
        dt = clock.tick(60) /  1000
        pygame.display.flip()


if __name__ == "__main__":
    main()
