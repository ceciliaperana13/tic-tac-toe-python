import pygame

#a pas oublier de faire 2 ia de difficulté 
"""Implementation d'une IA facile et difficile pour le morpion"""


#condition de victoire board , players, pygame
def check_victory(board, player):
    for row in board:
        if all(cell == player for cell in row):
            return True
    for col in range(3):
        if all (board[row][col] == player for row in range (3)):
            return True
      # Vérifier la diagonale principale
    if all(board[i][i] == player for i in range(3)):
        return True

    # Vérifier la diagonale secondaire
    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False
   
            
            #reste a verifier les diagonales voir une diagonale ou les deux ???
check_victory()            
            


