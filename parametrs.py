import pygame



pygame.init()

WIDTH = 1600
HEIGHT = 900
FPS = 60

pygame.init()  # pygame play
pygame.mixer.init() # sounds play #using with pygame 2.1.2
pygame.font.init()  # text

screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)  # create the window

clock = pygame.time.Clock()
