import pygame
import sys

pygame.init()
background_color = (50,50,50)

couleur_ligne = (238,130,238)
def dessiner_plateau():
    
    #dessiner verticale
    for x in range(3):
        pygame.draw.line(couleur_ligne, (50 * x, 0), (50 * x, 500), 2)
        
    #dessiner horizontale
    for y in range (3):
        pygame.draw.line(couleur_ligne, (50* y, 0 ), (50* y,500), 2)
        screen.pygame.Surface.blit(background_color)
pygame.quit()
sys.exit()

