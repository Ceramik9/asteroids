import pygame
from constants import LINE_WIDTH
from player import *

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)


    def update(self, dt):
        # must override
        pass

    def colides_with(self, other):
        radius_sum = self.radius + other.radius
        distance = self.position.distance_to(other.position)
        if distance <= radius_sum:
            return True
        if distance > radius_sum:
            return False

