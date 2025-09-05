import pygame

class PointsDisplay:
    def __init__(self, player):
        self.player = player
        self.font = pygame.font.Font(None, 36)

    def draw(self, screen):
        text = self.font.render(f"Points: {self.player.points}", True, (255, 255, 0))
        # Position at top-right (10 px margin)
        screen_width = screen.get_width()
        text_rect = text.get_rect(topright=(screen_width - 10, 10))
        screen.blit(text, text_rect)
