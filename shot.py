import pygame

from circleshape import CircleShape
import constants


class Shot(CircleShape):
    def __init__(self, x, y, velocity):
        super().__init__(x, y, constants.SHOT_RADIUS)
        self.velocity = velocity
    def draw(self, screen):
        constants.LINE_WIDTH
        pygame.draw.circle(screen, "white", self.position, constants.SHOT_RADIUS, constants.LINE_WIDTH)
    def update(self, dt):
        self.position += self.velocity * dt

    