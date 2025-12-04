morpion = [
    [".", ".", "."],
    [".", ".", "."],
    [".", ".", "."]
]


# affichage
def afficher(grille):
    for ligne in grille:
        print(" ".join(ligne))
    print()



def check_win(grille, joueur):
    # Lignes
    for row in grille:
        if row.count(joueur) == 3:
            return True
    # colonnes
    for c in range(3):
        if grille[0][c] == grille[1][c] == grille[2][c] == joueur:
            return True

    # diagonales
    if grille[0][0] == grille[1][1] == grille[2][2] == joueur:
        return True
    if grille[0][2] == grille[1][1] == grille[2][0] == joueur:
        return True

    return False



afficher(morpion)

current_player = "X"

for tour in range(9):
    print(f"Tour {tour + 1} — Joueur {current_player}")

    # demande position
    while True:
        try:
            ligne = int(input("Ligne (0-2) : "))
            colonne = int(input("Colonne (0-2) : "))

            if ligne not in range(3) or colonne not in range(3):
                print("Position invalide.")
                continue

            if morpion[ligne][colonne] != ".":
                print(" Cette case est déjà prise.")
                continue

            break

        except ValueError:
            print(" entre un nombre.")


    morpion[ligne][colonne] = current_player
    afficher(morpion)


    if check_win(morpion, current_player):
        print(f"Le joueur {current_player} a gagné !")
        break

    # Changement de joueur
    current_player = "O" if current_player == "X" else "X"

else:
    print(" Match nul !")


    #implementation IA facile et difficle mode grid
    