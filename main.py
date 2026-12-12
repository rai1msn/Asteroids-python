import pygame
import sys
from logger import log_state, log_event

from constants import *

from player import Player
from asteroids import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH} \nScreen height: {SCREEN_HEIGHT}")

    # Internal Values
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt: float = 0.0

    # Global Values
    score: int = 0
    score_to_award: int = 0

    # Making Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Setting class containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    # Creating Instances
    plr = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    font = pygame.font.Font(None, size=36)
    
    while True:
        log_state()

        # Event Queue
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return         
            
        screen.fill("black")
        score_surface = font.render(f"SCORE: {score}", True, "White")
        awarded_score_surface = font.render(f"+{score_to_award}!", True, "White")
        screen.blit(score_surface, (0, 0))
        screen.blit(awarded_score_surface, (20, 30))
        
        # Loops
        updatable.update(dt)
        for instance in drawable:
            instance.draw(screen)

        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    score_to_award = asteroid.get_score_to_award()
                    score += score_to_award
                    
                    shot.kill()
                    asteroid.handle_bullet_hit()
                    break

            if asteroid.collides_with(plr):
                log_event("player_hit")
                print(f"Game Over! You ended with a score of {score}!")
                sys.exit()
            
        
        dt = clock.tick(60) /  1000
        pygame.display.flip()


if __name__ == "__main__":
    main()
