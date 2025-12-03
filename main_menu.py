import pygame
import sys
import random
import game 

pygame.init()
WIDTH = 500
HEIGHT = 500

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Menu Tic Tac Toe")


background_title = pygame.image.load("./ressources/unnamed2.webp")
background_title = pygame.transform.scale(background_title, (WIDTH, HEIGHT))

font = pygame.font.SysFont(None, 36)
clock = pygame.time.Clock()
running = True

# Rectangles des boutons
btn_robot_rect = pygame.Rect(150, 260, 200, 50)
btn_multiplayers_rect = pygame.Rect(150, 340, 200, 50)
btn_quit_rect  = pygame.Rect(150, 420, 200, 50)

def draw_button(rect, text, mouse_pos):
    """Dessine un bouton avec effet hover"""
    if rect.collidepoint(mouse_pos):
        color = (128, 000, 128)  # violet
    else:
        color = (150, 150, 150)  # gris normal

    pygame.draw.rect(screen, color, rect)
    pygame.draw.rect(screen, (0, 0, 0), rect,2 )  # bordure noire 

    txt_surface = font.render(text, True, (0, 0, 0))
    txt_rect = txt_surface.get_rect(center=rect.center)
    screen.blit(txt_surface, txt_rect)

while running:
    mouse_pos = pygame.mouse.get_pos()

    # events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if btn_robot_rect.collidepoint(event.pos):
                print("Mode contre robot sélectionné!")
                # TODO: lancer le jeu contre robot ici
                
            elif btn_multiplayers_rect.collidepoint(event.pos):
                print("Mode multijoueur sélectionné!")
                # TODO: lancer le mode multi ici
                
            elif btn_quit_rect.collidepoint(event.pos):
                running = False

    
    screen.blit(background_title, (0, 0))

    # Draw buttons
    draw_button(btn_robot_rect, "Partie locale", mouse_pos)
    draw_button(btn_multiplayers_rect, "multijoueur", mouse_pos)
    draw_button(btn_quit_rect, "Quitter", mouse_pos)

    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()


            
