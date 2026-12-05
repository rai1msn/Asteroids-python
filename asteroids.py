import pygame
import random
from logger import log_event

from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x: float , y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        displacement: pygame.Vector2 = self.velocity * dt
        self.position += displacement

    def split(self) -> None:
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")

            random_angle = random.uniform(20, 50)
            vector_one = self.velocity.rotate(random_angle) * 1.2
            vector_two = self.velocity.rotate(-random_angle) * 1.2
            radius = self.radius - ASTEROID_MIN_RADIUS

            astr_one = Asteroid(self.position.x, self.position.y, radius)
            astr_two = Asteroid(self.position.x, self.position.y, radius)
            astr_one.velocity = vector_one
            astr_two.velocity = vector_two
