import pygame
import math

class Bullet:
    def __init__(self, x, y, target, speed=5, damage=10):
        self.x = x
        self.y = y
        self.target = target
        self.speed = speed
        self.damage = damage
        self.radius = 5

    def update(self):
        if self.target:
            dx = self.target.rect.centerx - self.x
            dy = self.target.rect.centery - self.y
            dist = math.hypot(dx, dy)
            if dist != 0:
                self.x += (dx / dist) * self.speed
                self.y += (dy / dist) * self.speed

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 0), (int(self.x), int(self.y)), self.radius)

    def has_hit_target(self):
        return self.target and self.target.rect.collidepoint(self.x, self.y)
