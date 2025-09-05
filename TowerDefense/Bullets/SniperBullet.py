import pygame
import math

class SniperBullet:
    def __init__(self, x, y, target, speed=20, damage=25):
        self.x = x
        self.y = y
        self.target = target
        self.speed = speed
        self.damage = damage

        # Calculate direction
        dx = target.rect.centerx - x
        dy = target.rect.centery - y
        distance = math.hypot(dx, dy)
        self.dir_x = dx / distance
        self.dir_y = dy / distance

        # Visual
        self.radius = 5
        self.color = (255, 255, 0)  # yellow

    def update(self):
        self.x += self.dir_x * self.speed
        self.y += self.dir_y * self.speed

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)

    def has_hit_target(self):
        return self.target.rect.collidepoint(self.x, self.y)
