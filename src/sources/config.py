import pygame
import os

from sound import Sound
from theme import Theme

class Config:

    def __init__(self):
        self.themes = []
        self._add_themes()
        self.idx = 0
        self.theme = self.themes[self.idx]
        self.font = pygame.font.SysFont('Arial', 15, bold=True)
        self.move_sound = Sound(
            os.path.join('/home/maverick/Downloads/master/assets/sounds/move.wav'))
        self.capture_sound = Sound(
            os.path.join('/home/maverick/Downloads/master/assets/sounds/capture.wav'))

    def change_theme(self):
        self.idx += 1
        self.idx %= len(self.themes)
        self.theme = self.themes[self.idx]

    def _add_themes(self):
        green = Theme((152, 251, 152), (34, 139,87), (255, 228, 225), (250, 235, 215), '#ebf0b6', '#d6dba1')
        red = Theme((240, 128, 128), (220, 20, 60), (255, 228, 225), (250, 235, 215), '#ebf0b6', '#d6dba1')
        blue = Theme((100, 149, 237), (0, 0, 205), (255, 228, 225), (250, 235, 215), '#ebf0b6', '#d6dba1')
        pink = Theme((255, 182, 193), (255, 20, 147), (255, 228, 225), (250, 235, 215), '#ebf0b6', '#d6dba1')
        purple = Theme((204, 132, 233), (123, 6, 170 ), (255, 228, 225), (250, 235, 215), '#ebf0b6', '#d6dba1')

        self.themes = [red, blue, pink, green, purple]