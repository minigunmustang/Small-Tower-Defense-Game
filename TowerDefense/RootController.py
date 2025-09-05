import pygame
import random
from Variables.GlobalVariables import SCREEN_HEIGHT, SCREEN_WIDTH, GRID_SIZE
from Commands.CreateWindow import create_window
from Commands.GridHelper import snap_to_grid
from Commands.ZombieControls import ZombieManager
from Towers.TestGun import Gun
from Towers.SniperGun import SniperGun
from Commands.PopupText import PopupText
from Commands.PointsDisplay import PointsDisplay
from Commands.DisplayWave import WaveDisplay
from Variables.PlayerHealth import PlayerHealth

player_health = PlayerHealth(max_health=100)
# --- Player class ---
class Player:
    def __init__(self, starting_points=400):
        self.points = starting_points
        self.popups = []

    def spend_points(self, cost):
        if self.points >= cost:
            self.points -= cost
            return True
        return False

    def earn_points(self, amount):
        self.points += amount

pygame.init()
screen = create_window(SCREEN_WIDTH, SCREEN_HEIGHT)

# --- Game objects ---
zombie_spawn_manager = ZombieManager(spawn_interval=2000)
guns = []
player = Player(starting_points=400)
points_display = PointsDisplay(player)

# --- Shop buttons ---
shop_buttons = [
    {"rect": pygame.Rect(10, 10, 80, 40), "type": "gun", "cost": 100, "class": Gun},
    {"rect": pygame.Rect(10, 60, 100, 40), "type": "sniper", "cost": 200, "class": SniperGun}
]
selected_gun_type = None
selected_class = None

# --- Background ---
background = pygame.image.load("Images/Map.png")

running = True
while running:
    mouse_pos = pygame.mouse.get_pos()

    # --- Event handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Mouse click
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            clicked_shop = False
            for btn in shop_buttons:
                if btn["rect"].collidepoint(event.pos):
                    if player.points >= btn["cost"]:
                        selected_gun_type = btn["type"]
                        selected_class = btn["class"]
                    clicked_shop = True

            if not clicked_shop and selected_gun_type:
                gun_x, gun_y = snap_to_grid(*event.pos, GRID_SIZE)
                if not any(g.rect.center == (gun_x, gun_y) for g in guns):
                    cost = next(btn["cost"] for btn in shop_buttons if btn["type"] == selected_gun_type)
                    if player.spend_points(cost):
                        guns.append(selected_class(gun_x, gun_y))
                        selected_gun_type = None

    # --- Draw background and grid ---
    screen.blit(background, (0, 0))
    for x in range(0, SCREEN_WIDTH, GRID_SIZE):
        pygame.draw.line(screen, (50, 50, 50), (x, 0), (x, SCREEN_HEIGHT))
    for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
        pygame.draw.line(screen, (50, 50, 50), (0, y), (SCREEN_WIDTH, y))

    # --- Update zombies ---
    zombie_spawn_manager.update(screen, player_health)
    wave_display = WaveDisplay(zombie_spawn_manager)

    # --- Update guns ---
    for gun in guns:
        gun.update(screen, zombie_spawn_manager.zombies, player)

    # --- Gun placement preview ---
    if selected_gun_type:
        preview_x, preview_y = snap_to_grid(*mouse_pos, GRID_SIZE)
        pygame.draw.rect(screen, (255, 255, 0), (preview_x - GRID_SIZE//2, preview_y - GRID_SIZE//2, GRID_SIZE, GRID_SIZE), 2)
        # Draw range circle
        gun_range = 200 if selected_gun_type == "gun" else 400
        pygame.draw.circle(screen, (0, 200, 0), (preview_x, preview_y), gun_range, 1)

    # --- Draw shop buttons ---
    for btn in shop_buttons:
        pygame.draw.rect(screen, (150, 75, 0), btn["rect"])
        font = pygame.font.Font(None, 24)
        text_label = "Gun" if btn["type"] == "gun" else "Sniper"
        text = font.render(f"{text_label} ({btn['cost']})", True, (255, 255, 255))
        screen.blit(text, (btn["rect"].x + 5, btn["rect"].y + 10))

    # --- Draw points ---
    points_display.draw(screen)

    # --- Draw popups ---
    for popup in player.popups[:]:
        popup.draw(screen)
        if not popup.is_alive():
            player.popups.remove(popup)

    wave_display.draw(screen)

        # --- Draw player health bar ---
    player_health.draw(screen, SCREEN_WIDTH)

    pygame.display.flip()

pygame.quit()
