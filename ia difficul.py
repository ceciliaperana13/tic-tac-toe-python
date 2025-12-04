import random

def ia_difficile_instantanee(plateau, joueur='O'):
    """
    IA quasi-instantanée pour le morpion.
    'O' = IA, 'X' = humain
    Combine stratégie fixe au début et Minimax ensuite.
    """
    
    def verifier_gagnant(p):
        for ligne in p:
            if ligne[0] == ligne[1] == ligne[2] and ligne[0] is not None:
                return ligne[0]
        for col in range(3):
            if p[0][col] == p[1][col] == p[2][col] and p[0][col] is not None:
                return p[0][col]
        if p[0][0] == p[1][1] == p[2][2] and p[0][0] is not None:
            return p[0][0]
        if p[0][2] == p[1][1] == p[2][0] and p[0][2] is not None:
            return p[0][2]
        return None

    def coups_vides(p):
        return [(i,j) for i in range(3) for j in range(3) if p[i][j] is None]

    def minimax(p, est_max):
        gagnant = verifier_gagnant(p)
        if gagnant == 'O': return 1
        if gagnant == 'X': return -1
        if not coups_vides(p): return 0

        if est_max:
            score = -float('inf')
            for i, j in coups_vides(p):
                p[i][j] = 'O'
                score = max(score, minimax(p, False))
                p[i][j] = None
                if score == 1: break
            return score
        else:
            score = float('inf')
            for i, j in coups_vides(p):
                p[i][j] = 'X'
                score = min(score, minimax(p, True))
                p[i][j] = None
                if score == -1: break
            return score

    # STRATEGIE FIXE POUR LES PREMIERS COUPS
    n_coups = 9 - len(coups_vides(plateau))
    
    # Premier coup : toujours au centre si libre
    if n_coups == 0:
        if plateau[1][1] is None:
            return (1, 1)
        else:
            return random.choice([(0,0), (0,2), (2,0), (2,2)])
    
    # Deuxième coup : jouer dans un coin si possible
    if n_coups == 1:
        for coin in [(0,0), (0,2), (2,0), (2,2)]:
            if plateau[coin[0]][coin[1]] is None:
                return coin

    # Ensuite : utiliser Minimax optimisé
    meilleur_score = -float('inf')
    meilleur_coup = random.choice(coups_vides(plateau))
    for i, j in coups_vides(plateau):
        plateau[i][j] = 'O'
        score = minimax(plateau, False)
        plateau[i][j] = None
        if score > meilleur_score:
            meilleur_score = score
            meilleur_coup = (i, j)
            if meilleur_score == 1:  # victoire immédiate
                break

    return meilleur_coup