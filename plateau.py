def dessiner_plateau():
    win.fill()
    for x in range(3):
        pygame.draw.line(win,couleur_ligne, (taille_cellule * x, 0), (taille_cellule *x, 500),2)
        
        #dessiner verticales
        for