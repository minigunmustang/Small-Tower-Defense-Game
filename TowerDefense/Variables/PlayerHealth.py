import pygame

class PlayerHealth:
    def __init__(self, max_health=100):
        self.max_health = max_health
        self.current_health = max_health

    def take_damage(self, amount):
        self.current_health = max(0, self.current_health - amount)

    def is_dead(self):
        return self.current_health <= 0

    def draw(self, screen, screen_width):
        bar_width = 300
        bar_height = 20
        x = (screen_width // 2) - (bar_width // 2)  # center top
        y = 10

        # Background (red)
        pygame.draw.rect(screen, (200, 0, 0), (x, y, bar_width, bar_height))
        # Fill (green)
        fill_width = int((self.current_health / self.max_health) * bar_width)
        pygame.draw.rect(screen, (0, 200, 0), (x, y, fill_width, bar_height))

        # Optional text
        font = pygame.font.Font(None, 24)
        text = font.render(f"{self.current_health}/{self.max_health}", True, (255, 255, 255))
        text_rect = text.get_rect(center=(screen_width // 2, y + bar_height // 2))
        screen.blit(text, text_rect)
