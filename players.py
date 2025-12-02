import pygame

#a pas oublier de faire 2 ia de difficulté 

#condition de victoire
def check_victory(board, player):
    for row in board:
        if all(cell == player for cell in row):
            return True
    for col in range(3):
        if all (board[row][col] == player for row in range (3)):
            return True
            
            #reste a verifier les diagonales voir une diagonale ou les deux ???
check_victory()            
            


