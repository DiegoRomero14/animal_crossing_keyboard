import os
import pygame

class SoundManager:
    def __init__(self):
        pygame.mixer.init()
        pygame.mixer.set_num_channels(64)

        self.enabled = True
        self.volume = 1.0

        self.sounds = {}

        for archivo in os.listdir("sounds"):
            if archivo.endswith(".wav"):
                tecla = os.path.splitext(archivo)[0].lower()

                self.sounds[tecla] = pygame.mixer.Sound(
                    os.path.join("sounds", archivo)
                )

    def set_volume(self, value):
        self.volume = value / 100

    def toggle(self):
        self.enabled = not self.enabled

    def play(self, tecla):
        if not self.enabled:
            return

        sonido = self.sounds.get(tecla)

        if sonido:
            sonido.set_volume(self.volume)
            sonido.play()