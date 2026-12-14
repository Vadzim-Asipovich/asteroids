import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float):
        super().__init__(x, y, radius)
    def draw(self, screen):
        # Draw the asteroid as a circle
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt):
        # Update the asteroid's position based on its velocity
        self.position += self.velocity * dt
    def split(self):
        # Split the asteroid into two smaller asteroids if its radius is greater than the minimum
        self.kill()  # Remove the original asteroid from the game
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            first_vector = self.velocity.rotate(angle)
            second_vector = self.velocity.rotate(-angle)
            first_asteroid = Asteroid(self.position.x, self.position.y, self.radius / 2)
            first_asteroid.velocity = first_vector*1.2
            second_asteroid = Asteroid(self.position.x, self.position.y, self.radius / 2)
            second_asteroid.velocity = second_vector*1.2