from circleshape import CircleShape
import pygame
from constants import *

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        self.velocity = pygame.Vector2(0, 0)

    def draw(self, screen: pygame.Surface) -> None:
                pygame.draw.circle(screen, "white", self.position, self.radius)
    
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    