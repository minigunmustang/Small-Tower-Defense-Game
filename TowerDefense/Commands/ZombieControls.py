import pygame
import random
from Enemies.Zombie import Zombie
from Enemies.FastZombie import FastZombie
from Variables.GlobalVariables import SCREEN_WIDTH, SCREEN_HEIGHT

class ZombieManager:
    def __init__(self, spawn_interval=2000, wave_size=10):
        self.zombies = []
        self.last_spawn_time = pygame.time.get_ticks()
        self.spawn_interval = spawn_interval
        self.wave = 1
        self.wave_size = wave_size  # number of zombies per wave
        self.zombies_spawned_in_wave = 0

    def update(self, screen, player_health=None):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_spawn_time > self.spawn_interval:
            self.spawn_zombie()
            self.last_spawn_time = current_time

        for zombie in self.zombies[:]:
            zombie.update()
            zombie.draw(screen)

            # If zombie escapes left side, remove it and damage player
            if zombie.rect.right < 0:
                self.zombies.remove(zombie)
                if player_health:
                  player_health.take_damage(10)  # 👈 each zombie deals 10 dmg


    def spawn_zombie(self):
        # Progr essive HP and speed
        base_hp = 50 + (self.wave * 5)
        base_speed = 3 + (self.wave * 0.1)

        # 10% chance to spawn FastZombie
        if random.random() < 0.1:
            zombie = FastZombie(
                SCREEN_WIDTH - 20,
                SCREEN_HEIGHT - 800,
                hp=int(base_hp * 0.6),
                speed=7 + self.wave * 0.1
            )
        else:
            zombie = Zombie(
                SCREEN_WIDTH - 20,
                SCREEN_HEIGHT - 800,
                hp=int(base_hp)
            )
            zombie.speed = base_speed

        self.zombies.append(zombie)
