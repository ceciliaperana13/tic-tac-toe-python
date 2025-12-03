import pygame
import sys
import random

pygame.init()

WIDTH = 500
HEIGHT = 500
LINE_WIDTH = 10
LINE_COLOR = (255, 255, 255)
BG_COLOR = (23, 145, 135)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic-Tac-Toe")

# Charger l'image de fond pour le menu
background_title = pygame.image.load("./ressources/unnamed2.webp")
background_title = pygame.transform.scale(background_title, (WIDTH, HEIGHT))

screen.fill(BG_COLOR)

board = [[None]*3 for _ in range(3)]
current_player = 1  # Player 1 ou Player 2
game_over = False
winner = None
game_mode = None  # None = menu, "PVP" = Player vs Player, "PVA" = Player vs AI

# IA facile
def ia_facile(plateau):
    """IA simple qui choisit aléatoirement une case vide"""
    cases_vides = []
    for ligne in range(3):
        for colonne in range(3):
            if plateau[ligne][colonne] is None:
                cases_vides.append((ligne, colonne))
    
    if cases_vides:
        return random.choice(cases_vides)
    return None

# draw board
def draw_lines():
    pygame.draw.line(screen, LINE_COLOR, (0, HEIGHT // 3), (WIDTH, HEIGHT // 3), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (0, 2 * HEIGHT // 3), (WIDTH, 2 * HEIGHT // 3), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (WIDTH // 3, 0), (WIDTH // 3, HEIGHT), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (2 * WIDTH // 3, 0), (2 * WIDTH // 3, HEIGHT), LINE_WIDTH)

# draw X and O
def draw_symbols():
    font = pygame.font.SysFont(None, 100)
    for row in range(3):
        for col in range(3):
            player = board[row][col]
            if player is not None:
                color = RED if player == 1 else BLUE
                symbol = "X" if player == 1 else "O"
                text = font.render(symbol, True, color)
                x = col * (WIDTH // 3) + (WIDTH // 6) - text.get_width() // 2
                y = row * (HEIGHT // 3) + (HEIGHT // 6) - text.get_height() // 2
                screen.blit(text, (x, y))

def get_clicked_cell(pos):
    x, y = pos
    row = y // (HEIGHT // 3)
    col = x // (WIDTH // 3)
    return row, col

# check win
def check_winner():
    # lignes
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] and board[row][0] is not None:
            return board[row][0]
    
    # colonnes
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] is not None:
            return board[0][col]
    
    # diagonales
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None:
        return board[0][2]
    
    return None

def is_board_full():
    for row in range(3):
        for col in range(3):
            if board[row][col] is None:
                return False
    return True

def display_message(message):
    font = pygame.font.SysFont(None, 50)
    text = font.render(message, True, (255, 255, 255))
    text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    
    # Fond semi-transparent
    s = pygame.Surface((WIDTH, 80))
    s.set_alpha(200)
    s.fill((0, 0, 0))
    screen.blit(s, (0, HEIGHT // 2 - 40))
    
    screen.blit(text, text_rect)
    
    # redemarrage game
    small_font = pygame.font.SysFont(None, 30)
    restart_text = small_font.render("Appuyez sur R pour rejouer", True, (255, 255, 255))
    restart_rect = restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50))
    screen.blit(restart_text, restart_rect)

def display_menu():
    # Afficher l'image de fond
    screen.blit(background_title, (0, 0))
    
    # Titre
    title_font = pygame.font.SysFont(None, 70)
    title_text = title_font.render("TIC-TAC-TOE", True, (255, 255, 255))
    title_rect = title_text.get_rect(center=(WIDTH // 2, 80))
    screen.blit(title_text, title_rect)
    
    # Bouton Joueur vs Joueur
    button_font = pygame.font.SysFont(None, 40)
    pvp_text = button_font.render("1. Joueur vs Joueur", True, (255, 255, 255))
    pvp_rect = pvp_text.get_rect(center=(WIDTH // 2, 200))
    
    # Rectangle de fond pour le bouton
    pvp_bg = pygame.Rect(pvp_rect.x - 20, pvp_rect.y - 10, pvp_rect.width + 40, pvp_rect.height + 20)
    pygame.draw.rect(screen, (255, 255, 255), pvp_bg, 3)
    screen.blit(pvp_text, pvp_rect)
    
    # Bouton Joueur vs IA
    pva_text = button_font.render("2. Joueur vs IA", True, (255, 255, 255))
    pva_rect = pva_text.get_rect(center=(WIDTH // 2, 300))
    
    pva_bg = pygame.Rect(pva_rect.x - 20, pva_rect.y - 10, pva_rect.width + 40, pva_rect.height + 20)
    pygame.draw.rect(screen, (255, 255, 255), pva_bg, 3)
    screen.blit(pva_text, pva_rect)
    
    # Instructions
    inst_font = pygame.font.SysFont(None, 25)
    inst_text = inst_font.render("Cliquez sur un mode ou appuyez sur 1 ou 2", True, (255, 255, 255))
    inst_rect = inst_text.get_rect(center=(WIDTH // 2, 420))
    screen.blit(inst_text, inst_rect)
    
    pygame.display.update()
    
    return pvp_bg, pva_bg

def reset_game():
    global board, current_player, game_over, winner
    board = [[None]*3 for _ in range(3)]
    current_player = 1
    game_over = False
    winner = None
    screen.fill(BG_COLOR)
    draw_lines()
    pygame.display.update()

def ia_turn():
    """Exécute le tour de l'IA"""
    global current_player, game_over, winner
    
    pygame.time.wait(500)  # Petit délai pour que ce soit plus naturel
    
    coup = ia_facile(board)
    if coup:
        row, col = coup
        board[row][col] = current_player
        
        # Redessiner
        screen.fill(BG_COLOR)
        draw_lines()
        draw_symbols()
        pygame.display.update()
        
        # Vérifier victoire
        winner = check_winner()
        if winner:
            game_over = True
            message = "Vous gagnez!" if winner == 1 else "L'IA gagne!"
            display_message(message)
            pygame.display.update()
        elif is_board_full():
            game_over = True
            display_message("Match nul!")
            pygame.display.update()
        else:
            current_player = 1  # Retour au joueur

# Afficher le menu au démarrage
pvp_button, pva_button = display_menu()

# Boucle principale
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # Gestion du menu
        if game_mode is None:
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                if pvp_button.collidepoint(pos):
                    game_mode = "PVP"
                    reset_game()
                elif pva_button.collidepoint(pos):
                    game_mode = "PVA"
                    reset_game()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    game_mode = "PVP"
                    reset_game()
                elif event.key == pygame.K_2:
                    game_mode = "PVA"
                    reset_game()
        
        # Gestion du jeu
        else:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    reset_game()
                elif event.key == pygame.K_m:
                    game_mode = None
                    pvp_button, pva_button = display_menu()
            
            if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                # En mode PVA, seul le joueur 1 peut cliquer
                if game_mode == "PVA" and current_player == 2:
                    continue
                
                pos = pygame.mouse.get_pos()
                row, col = get_clicked_cell(pos)
                
                # Si case vide
                if board[row][col] is None:
                    board[row][col] = current_player
                    
                    # Redessiner
                    screen.fill(BG_COLOR)
                    draw_lines()
                    draw_symbols()
                    pygame.display.update()
                    
                    # Vérifier victoire
                    winner = check_winner()
                    if winner:
                        game_over = True
                        if game_mode == "PVP":
                            display_message(f"Player {winner} gagne!")
                        else:
                            message = "Vous gagnez!" if winner == 1 else "L'IA gagne!"
                            display_message(message)
                        pygame.display.update()
                    elif is_board_full():
                        game_over = True
                        display_message("Match nul!")
                        pygame.display.update()
                    else:
                        # Changer de joueur
                        current_player = 2 if current_player == 1 else 1
                        
                        # Si mode IA et c'est le tour de l'IA
                        if game_mode == "PVA" and current_player == 2 and not game_over:
                            ia_turn()

pygame.quit()
sys.exit()