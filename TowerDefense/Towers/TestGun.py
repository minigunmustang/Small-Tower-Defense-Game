import pygame
import math
from Bullets.Bullet import Bullet
from Commands.PopupText import PopupText

class Gun:
    def __init__(self, x, y, fire_rate=1000, range_radius=200):
        self.x = x
        self.y = y
        self.fire_rate = fire_rate
        self.last_shot_time = pygame.time.get_ticks()
        self.bullets = []
        self.range_radius = range_radius

        self.image = pygame.Surface((40, 20), pygame.SRCALPHA)
        pygame.draw.rect(self.image, (0, 255, 0), self.image.get_rect())
        self.original_image = self.image
        self.rect = self.image.get_rect(center=(x, y))

    def update(self, screen, zombies, player=None):
        rotated_image = self.image
        rotated_rect = self.rect

        if zombies:
            closest = min(zombies, key=lambda z: math.hypot(z.rect.centerx - self.x, z.rect.centery - self.y))
            dx = closest.rect.centerx - self.x
            dy = closest.rect.centery - self.y
            dist = math.hypot(dx, dy)

            if dist <= self.range_radius:
                angle = math.degrees(math.atan2(-dy, dx))
                rotated_image = pygame.transform.rotate(self.original_image, angle)
                rotated_rect = rotated_image.get_rect(center=(self.x, self.y))

                current_time = pygame.time.get_ticks()
                if current_time - self.last_shot_time > self.fire_rate:
                    self.bullets.append(Bullet(self.x, self.y, closest))
                    self.last_shot_time = current_time

        screen.blit(rotated_image, rotated_rect.topleft)

        for bullet in self.bullets[:]:
            bullet.update()
            bullet.draw(screen)
            if bullet.has_hit_target():
                bullet.target.hp -= bullet.damage
                self.bullets.remove(bullet)
                if bullet.target.hp <= 0 and bullet.target in zombies:
                    zombies.remove(bullet.target)
                    if player:
                        player.earn_points(10)
                        player.popups.append(PopupText(bullet.target.rect.centerx, bullet.target.rect.centery, "+10"))
