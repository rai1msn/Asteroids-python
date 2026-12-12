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
        difference: float = ASTEROID_MAX_RADIUS - ASTEROID_MIN_RADIUS
        division: float = difference / ASTEROID_KINDS
        radius: float = ASTEROID_MIN_RADIUS + (division * self.kind)

        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        displacement: pygame.Vector2 = self.velocity * dt
        self.position += displacement

    def split(self, num: int) -> None:
        log_event("asteroid_split")
        speed_multiplier = SPLIT_SPEED_MULTIPLIER / self.kind

        for i in range(num):
            random_angle = random.uniform(-360, 360)
            new_vector = self.velocity.rotate(random_angle) * speed_multiplier
            new_kind = self.kind - 1
            new_astr = Asteroid(self.position.x, self.position.y, new_kind)
            new_astr.velocity = new_vector


    def handle_bullet_hit(self):
        self.kill()
        
        if self.kind == 1:
            return
        else:
            self.split(self.kind - 1 if self.kind > 2 else self.kind)
            return

    def get_score_to_award(self) -> int:
        return ASTEROID_KINDS - self.kind + 1
