import random

def afficher(grille):
    for ligne in grille:
        print(" ".join(ligne))
    print()

def verifier_victoire(grille, joueur):
    for row in grille:
        if row.count(joueur) == 3:
            return True
    for col in range(3):
        if grille[0][col] == grille[1][col] == grille[2][col] == joueur:
            return True
    if grille[0][0] == grille[1][1] == grille[2][2] == joueur:
        return True
    if grille[0][2] == grille[1][1] == grille[2][0] == joueur:
        return True
    return False

def coups_possibles(grille):
    libres = []
    for i in range(3):
        for j in range(3):
            if grille[i][j] == ".":
                libres.append((i, j))
    return libres

def ia_facile(grille):
    return random.choice(coups_possibles(grille))

SCORES = {"O": 1, "X": -1, "NUL": 0}

def etat_jeu(grille):
    if verifier_victoire(grille, "X"): return "X"
    if verifier_victoire(grille, "O"): return "O"
    for i in range(3):
        for j in range(3):
            if grille[i][j] == ".":
                return None
    return "NUL"

def minimax(grille, joueur):
    resultat = etat_jeu(grille)
    if resultat is not None:
        return SCORES[resultat], None

    if joueur == "O":
        meilleur_score = -999
        meilleur_coup = None
        for i, j in coups_possibles(grille):
            grille[i][j] = "O"
            score, _ = minimax(grille, "X")
            grille[i][j] = "."
            if score > meilleur_score:
                meilleur_score = score
                meilleur_coup = (i, j)
        return meilleur_score, meilleur_coup
    else:
        meilleur_score = 999
        meilleur_coup = None
        for i, j in coups_possibles(grille):
            grille[i][j] = "X"
            score, _ = minimax(grille, "O")
            grille[i][j] = "."
            if score < meilleur_score:
                meilleur_score = score
                meilleur_coup = (i, j)
        return meilleur_score, meilleur_coup

def ia_difficile(grille):
    _, coup = minimax(grille, "O")
    return coup

def obtenir_saisie_joueur(grille, joueur_actuel):
    while True:
        try:
            ligne = int(input(f"Joueur {joueur_actuel} - Ligne (0-2) : "))
            colonne = int(input(f"Joueur {joueur_actuel} - Colonne (0-2) : "))

            if ligne not in range(3) or colonne not in range(3):
                print("❌ Position invalide (0, 1 ou 2 seulement).")
                continue
            if grille[ligne][colonne] != ".":
                print("❌ Cette case est déjà prise.")
                continue
            return ligne, colonne
        except ValueError:
            print("❌ Entre un nombre (0, 1 ou 2).")

def choisir_mode():
    print("\n=== MORPION ULTIMATE ===")
    print("1 = Humain vs IA Facile")
    print("2 = Humain vs IA Difficile ⭐")
    print("3 = Joueur vs Joueur")
    
    while True:
        try:
            mode = input("\n👉 CHOISIS TON MODE (1, 2 ou 3) : ").strip()
            mode = mode.replace(" ", "")  
            
            if mode not in ["1", "2", "3"]:
                print("❌ Tape 1, 2 ou 3 seulement !")
                continue
            return mode
        except:
            print("❌ Erreur, tape 1, 2 ou 3.")

def jouer_partie(mode):
    morpion = [
        [".", ".", "."],
        [".", ".", "."],
        [".", ".", "."]
    ]
    
    print(f"\n✅ Mode {mode} sélectionné !")
    afficher(morpion)
    joueur_actuel = "X"

    for tour in range(9):
        print(f"\n🔥 Tour {tour + 1} — {joueur_actuel}")

        if mode == "3":  # Joueur vs Joueur
            ligne, colonne = obtenir_saisie_joueur(morpion, joueur_actuel)
        elif joueur_actuel == "O":  # IA joue
            print("🤖 Tour de l'IA...")
            if mode == "1":
                ligne, colonne = ia_facile(morpion)
            else:  # mode 2
                ligne, colonne = ia_difficile(morpion)
            print(f"IA joue en [{ligne},{colonne}]")
        else:  # Humain joue
            ligne, colonne = obtenir_saisie_joueur(morpion, joueur_actuel)

        morpion[ligne][colonne] = joueur_actuel
        afficher(morpion)

        if verifier_victoire(morpion, joueur_actuel):
            print(f"🎉 {joueur_actuel} a GAGNÉ !")
            return

        joueur_actuel = "O" if joueur_actuel == "X" else "X"
    else:
        print("🤝 Match NUL !")

# === BOUCLE PRINCIPALE ===
while True:
    mode = choisir_mode()
    jouer_partie(mode)
    
    rejouer = input("\n🔄 Rejouer ? (oui/non) : ").strip().lower()
    if rejouer != "oui":
        print("👋 Merci d'avoir joué ! À bientôt !")
        break
    print("\n" + "="*30)