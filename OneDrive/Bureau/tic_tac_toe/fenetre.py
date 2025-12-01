import pygame
import sys

pygame.init()
screen =pygame.display.set_mode ((900,500))
pygame.display.set_caption ("tic-tac-toe")
screen.fill((255,255,255))
pygame.display.flip()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()