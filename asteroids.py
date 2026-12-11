import pygame
import random
from logger import log_event

from circleshape import CircleShape

from constants.asteroids_config import *
from constants.game_config import LINE_WIDTH

class Asteroid(CircleShape):
    def __init__(self, x: float , y: float, kind: int) -> None:
        self.kind = kind

        # for calculating radius
        difference: int = ASTEROID_MAX_RADIUS - ASTEROID_MIN_RADIUS
        division: float = difference / ASTEROID_KINDS
        radius: float = ASTEROID_MIN_RADIUS + (division * self.kind)

        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        displacement: pygame.Vector2 = self.velocity * dt
        self.position += displacement

    def split(self) -> None:
        log_event("asteroid_split")

        random_angle = random.uniform(20, 50)
        vector_one = self.velocity.rotate(random_angle) * 1.2
        vector_two = self.velocity.rotate(-random_angle) * 1.2
        kind: int = self.kind - 1

        astr_one = Asteroid(self.position.x, self.position.y, kind)
        astr_two = Asteroid(self.position.x, self.position.y, kind)
        astr_one.velocity = vector_one
        astr_two.velocity = vector_two

    def handle_bullet_hit(self):
        self.kill()
        
        if self.kind == 1:
            return
        else:
            self.split()
            return

    def get_score_to_award(self) -> int:
        return ASTEROID_KINDS - self.kind + 1
