import pygame
import math
from Bullets.SniperBullet import SniperBullet
from Commands.PopupText import PopupText

class SniperGun:
    def __init__(self, x, y, fire_rate=2000, range_radius=1000, bullet_damage=25):
        self.x = x
        self.y = y
        self.fire_rate = fire_rate  # milliseconds between shots
        self.last_shot_time = pygame.time.get_ticks()
        self.bullets = []
        self.range_radius = range_radius
        self.bullet_damage = bullet_damage

        # Visual representation (longer gun)
        self.image = pygame.Surface((60, 15), pygame.SRCALPHA)
        pygame.draw.rect(self.image, (255, 0, 0), self.image.get_rect())  # red gun
        self.original_image = self.image
        self.rect = self.image.get_rect(center=(x, y))

    def update(self, screen, zombies, player=None):
        rotated_image = self.image
        rotated_rect = self.rect

        if zombies:
            # Find closest zombie
            closest = min(zombies, key=lambda z: math.hypot(z.rect.centerx - self.x, z.rect.centery - self.y))
            dx = closest.rect.centerx - self.x
            dy = closest.rect.centery - self.y
            dist = math.hypot(dx, dy)

            # Only shoot if within range
            if dist <= self.range_radius:
                angle = math.degrees(math.atan2(-dy, dx))
                rotated_image = pygame.transform.rotate(self.original_image, angle)
                rotated_rect = rotated_image.get_rect(center=(self.x, self.y))

                # Shoot bullets
                current_time = pygame.time.get_ticks()
                if current_time - self.last_shot_time > self.fire_rate:
                    bullet = SniperBullet(self.x, self.y, closest, damage=self.bullet_damage)
                    self.bullets.append(bullet)
                    self.last_shot_time = current_time

        # Draw gun
        screen.blit(rotated_image, rotated_rect.topleft)

        # Update bullets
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
                        if hasattr(player, "popups"):
                            player.popups.append(PopupText(bullet.target.rect.centerx, bullet.target.rect.centery, "+10"))
