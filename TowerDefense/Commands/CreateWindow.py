import pygame
from Variables.GlobalVariables import SCREEN_WIDTH, SCREEN_HEIGHT

def create_window(width=SCREEN_WIDTH, height=SCREEN_HEIGHT):
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Tower Defense")
    return screen
