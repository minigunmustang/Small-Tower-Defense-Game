import pygame

class FastZombie:
    def __init__(self, x, y, hp=30, speed=7):  # lower HP, faster speed
        # Visual representation
        self.image = pygame.Surface((40, 40))
        self.image.fill((0, 200, 200))  # cyan to distinguish
        self.rect = self.image.get_rect(topleft=(x, y))

        self.max_hp = hp
        self.hp = hp
        self.speed = speed

    def update(self):
        # Follow the path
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
        # Draw zombie
        screen.blit(self.image, self.rect.topleft)

        # Draw health bar above the zombie
        bar_width = self.rect.width
        bar_height = 5
        fill = int(bar_width * (self.hp / self.max_hp))
        outline_rect = pygame.Rect(self.rect.x, self.rect.y - 8, bar_width, bar_height)
        fill_rect = pygame.Rect(self.rect.x, self.rect.y - 8, fill, bar_height)
        pygame.draw.rect(screen, (255, 0, 0), outline_rect)   # red background
        pygame.draw.rect(screen, (0, 255, 0), fill_rect)      # green fill
