import pygame

class PopupText:
    def __init__(self, x, y, text, color=(0, 255, 0), duration=1000):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.duration = duration
        self.start_time = pygame.time.get_ticks()
        self.font = pygame.font.Font(None, 30)

    def draw(self, screen):
        elapsed = pygame.time.get_ticks() - self.start_time
        if elapsed < self.duration:
            alpha = max(0, 255 - int((elapsed / self.duration) * 255))
            text_surf = self.font.render(self.text, True, self.color)
            text_surf.set_alpha(alpha)
            screen.blit(text_surf, (self.x, self.y - (elapsed // 20)))

    def is_alive(self):
        return pygame.time.get_ticks() - self.start_time < self.duration
