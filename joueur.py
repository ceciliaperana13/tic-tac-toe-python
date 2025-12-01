import pygame

player1 = "X"
player2 = "O"

def player_turn(turn):
    if turn % 2 == 0:
        return player1
    else:
        return player2
