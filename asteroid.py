from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen, color="white"):
        pygame.draw.circle(screen, color, self.position, self.radius, LINE_WIDTH)
        
    def update(self, dt):
        self.position += (self.velocity * dt)
        
    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        new_velocity = self.velocity.rotate(angle)
        new_velocity2 = self.velocity.rotate(-angle)
        self.radius -= ASTEROID_MIN_RADIUS
        new_asteroid1 = Asteroid(self.position[0], self.position[1], self.radius)
        new_asteroid2 = Asteroid(self.position[0], self.position[1], self.radius)
        new_asteroid1.velocity = new_velocity*1.2
        new_asteroid2.velocity = new_velocity2*1.2
        
        