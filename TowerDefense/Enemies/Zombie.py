import pygame

class Zombie:
    def __init__(self, x, y, hp=50, speed=3):
        # Box instead of image for now
        self.image = pygame.Surface((64, 64))
        self.image.fill((0, 200, 0))  # normal green
        self.rect = self.image.get_rect(topleft=(x, y))

        self.speed = speed
        self.max_hp = hp
        self.hp = hp

        # Hit flash variables
        self.is_hit = False
        self.hit_timer = 0
        self.hit_duration = 150  # ms to stay red

    def take_damage(self, amount):
        """Reduce HP and trigger flash effect."""
        self.hp -= amount
        self.is_hit = True
        self.hit_timer = pygame.time.get_ticks()

    def update(self):
        # Reset flash after duration
        if self.is_hit and pygame.time.get_ticks() - self.hit_timer > self.hit_duration:
            self.is_hit = False

        # Movement path
        if self.rect.x > 1095:
            self.rect.x -= self.speed
        else:
            if self.rect.y < 380:
                self.rect.y += self.speed
            else:
                if self.rect.x > 500:
                    self.rect.x -= self.speed
                else:
                    if self.rect.y < 630:
                        self.rect.y += self.speed
                    else:
                        if self.rect.x > -100:
                            self.rect.x -= self.speed

    def draw(self, screen):
        # Flash red when hit
        if self.is_hit:
            temp_image = pygame.Surface((64, 64))
            temp_image.fill((255, 0, 0))
            screen.blit(temp_image, self.rect.topleft)
        else:
            screen.blit(self.image, self.rect.topleft)

        # Draw health bar
        bar_width = 64
        bar_height = 5
        fill = bar_width * (self.hp / self.max_hp)
        pygame.draw.rect(screen, (255, 0, 0), (self.rect.x, self.rect.y - 10, bar_width, bar_height))
        pygame.draw.rect(screen, (0, 255, 0), (self.rect.x, self.rect.y - 10, fill, bar_height))
