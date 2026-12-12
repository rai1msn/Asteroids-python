import pygame

from circleshape import CircleShape
from shot import Shot

from constants.player_config import *
from constants.game_config import LINE_WIDTH

class Player(CircleShape):
    def __init__(self, x, y)  -> None :
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation: float = 0.0
        self.last_shot: float = 0.0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt: float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt: float) -> None:
        unit_vector = pygame.Vector2(0,1)
        rotated_unit_vector = unit_vector.rotate(self.rotation)
        speed_multiplied_rotated_vector = rotated_unit_vector * dt * PLAYER_SPEED
        self.position += speed_multiplied_rotated_vector

    def shoot(self, now):
        if (now - self.last_shot) < PLAYER_SHOOTING_COOLDOWN:
            return

        shot = Shot(self.position.x, self.position.y)
        unit_vector = pygame.Vector2(0, 1)
        rotated_unit_vector = unit_vector.rotate(self.rotation)
        speed_multiplied_rotated_vector = rotated_unit_vector * PLAYER_SHOT_SPEED
        shot.velocity = speed_multiplied_rotated_vector

        self.last_shot = now

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move(dt)
        elif keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move(-dt)

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rotate(-dt)
        elif keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rotate(dt)

        if keys[pygame.K_SPACE]:
            self.shoot(pygame.time.get_ticks())

        

