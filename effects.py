import pygame
from parametrs import screen

pygame.init()


def print_text(message, x, y, font_color=(0, 0, 0), font_type='fonts/Runic_Regular.ttf', font_size=50):
    font_type = pygame.font.Font(font_type, font_size)
    text = font_type.render(message, True, font_color)
    screen.blit(text, (x, y))
