import pygame
from Variables.GlobalVariables import SCREEN_HEIGHT,SCREEN_WIDTH

class WaveDisplay:
    def __init__(self, zombie_manager):
        self.zombie_manager = zombie_manager
        self.font = pygame.font.Font(None, 36)  # adjust size as needed

    def draw(self, screen):
        wave_text = self.font.render(f"Wave: {self.zombie_manager.wave}", True, (255, 255, 0))
        screen.blit(wave_text, (1250, 10))  # top-left corner, below points display
