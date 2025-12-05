import pygame
import sys
import random

pygame.init()

# Constantes graphiques
WIDTH = 600
HEIGHT = 600
LINE_WIDTH = 10
LINE_COLOR = (255, 255, 255)
BG_COLOR = (23, 145, 135)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic-Tac-Toe")

# Image de fond pour le menu
background_title = pygame.image.load("./ressources/unnamed2.webp")
background_title = pygame.transform.scale(background_title, (WIDTH, HEIGHT))


# ===== FONCTIONS DE CRÉATION D'ÉTAT =====

def create_board():
    """Crée une grille vide 3x3"""
    return [[None, None, None] for _ in range(3)]


def create_game_state():
    
    return {
        'board': create_board(),
        'current_player': 1,
        'game_over': False,
        'winner': None,
        'game_mode': None,
        'ia_type': "easy"
    }


def reset_game_state(state):
    
    state['board'] = [[None, None, None] for _ in range(3)]
    state['current_player'] = 1
    state['game_over'] = False
    state['winner'] = None
    screen.fill(BG_COLOR)
    draw_grid_lines()
    display_turn_indicator(state)
    pygame.display.update()


# ===== FONCTIONS IA =====

def get_easy_ai_move(board):
    """IA facile : choix aléatoire"""
    empty_cells = [(x, y) for y in range(3) for x in range(3) if board[y][x] is None]
    return random.choice(empty_cells) if empty_cells else None


def check_winner_internal(board_state):
    """Vérifie le gagnant pour une board donnée (pour minimax)"""
    # Lignes
    for y in range(3):
        if board_state[y][0] == board_state[y][1] == board_state[y][2] and board_state[y][0] is not None:
            return board_state[y][0]
    # Colonnes
    for x in range(3):
        if board_state[0][x] == board_state[1][x] == board_state[2][x] and board_state[0][x] is not None:
            return board_state[0][x]
    # Diagonales
    if board_state[0][0] == board_state[1][1] == board_state[2][2] and board_state[0][0] is not None:
        return board_state[0][0]
    if board_state[0][2] == board_state[1][1] == board_state[2][0] and board_state[0][2] is not None:
        return board_state[0][2]
    return None


def get_empty_cells(board_state):
    """Retourne les cellules vides"""
    return [(x, y) for y in range(3) for x in range(3) if board_state[y][x] is None]


def minimax(board_state, is_max):
    
    winner_internal = check_winner_internal(board_state)
    if winner_internal == 2:
        return 1
    if winner_internal == 1:
        return -1
    if not get_empty_cells(board_state):
        return 0

    if is_max:
        score = -float('inf')
        for x, y in get_empty_cells(board_state):
            board_state[y][x] = 2
            score = max(score, minimax(board_state, False))
            board_state[y][x] = None
            if score == 1:
                break
        return score
    else:
        score = float('inf')
        for x, y in get_empty_cells(board_state):
            board_state[y][x] = 1
            score = min(score, minimax(board_state, True))
            board_state[y][x] = None
            if score == -1:
                break
        return score


def get_hard_ai_minimax_move(board):
    
    empty = get_empty_cells(board)
    if not empty:
        return None

    best_score = -float('inf')
    best_move = random.choice(empty)
    for x, y in empty:
        board[y][x] = 2
        score = minimax(board, False)
        board[y][x] = None
        if score > best_score:
            best_score = score
            best_move = (x, y)
            if best_score == 1:
                break
    return best_move


def check_possible_moves(board, lines, player):
    
    for line in lines:
        # Récupère les valeurs de cette ligne
        values = [board[y][x] for x, y in line]
        
        # Si la ligne a 2 symboles du joueur et 1 case vide
        if values.count(player) == 2 and values.count(None) == 1:
            # Trouve la case vide
            index = values.index(None)
            x, y = line[index]
            return (x, y)
    
    return None


def check_possible_moves(board, lines, player):
    for line in lines:
        values = [board[y][x] for x, y in line]
        if values.count(player) == 2 and values.count(None) == 1:
            index = values.index(None)
            x, y = line[index]
            return (x, y)
    return None


def get_hard_ai_move(board):
    lines = [
        [(0, 0), (1, 0), (2, 0)],
        [(0, 1), (1, 1), (2, 1)],
        [(0, 2), (1, 2), (2, 2)],
        [(0, 0), (0, 1), (0, 2)],
        [(1, 0), (1, 1), (1, 2)],
        [(2, 0), (2, 1), (2, 2)],
        [(0, 0), (1, 1), (2, 2)],
        [(0, 2), (1, 1), (2, 0)]
    ]

    move = check_possible_moves(board, lines, player=2)
    if move:
        return move

    move = check_possible_moves(board, lines, player=1)
    if move:
        return move

    if board[1][1] is None:
        return (1, 1)

    opposite_corners = [
        ((0, 0), (2, 2)),
        ((2, 2), (0, 0)),
        ((0, 2), (2, 0)),
        ((2, 0), (0, 2))
    ]
    
    for player_corner, opposite_corner in opposite_corners:
        px, py = player_corner
        ox, oy = opposite_corner
        if board[py][px] == 1 and board[oy][ox] is None:
            return opposite_corner

    corners = [(0, 0), (2, 0), (0, 2), (2, 2)]
    for x, y in corners:
        if board[y][x] is None:
            return (x, y)

    sides = [(1, 0), (0, 1), (2, 1), (1, 2)]
    for x, y in sides:
        if board[y][x] is None:
            return (x, y)

    for y in range(3):
        for x in range(3):
            if board[y][x] is None:
                return (x, y)
    
    return None


# ===== FONCTIONS D'AFFICHAGE =====

def draw_grid_lines():
    """Dessine les lignes de la grille"""
    pygame.draw.line(screen, LINE_COLOR, (0, HEIGHT // 3), (WIDTH, HEIGHT // 3), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (0, 2 * HEIGHT // 3), (WIDTH, 2 * HEIGHT // 3), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (WIDTH // 3, 0), (WIDTH // 3, HEIGHT), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (2 * WIDTH // 3, 0), (2 * WIDTH // 3, HEIGHT), LINE_WIDTH)


def draw_board_symbols(board):
    """Dessine les X et O sur le plateau"""
    font = pygame.font.SysFont(None, 100)
    for y in range(3):
        for x in range(3):
            player = board[y][x]
            if player is not None:
                color = RED if player == 1 else BLUE
                symbol = "X" if player == 1 else "O"
                text = font.render(symbol, True, color)
                draw_x = x * (WIDTH // 3) + (WIDTH // 6) - text.get_width() // 2
                draw_y = y * (HEIGHT // 3) + (HEIGHT // 6) - text.get_height() // 2
                screen.blit(text, (draw_x, draw_y))


def display_turn_indicator(state):
    """Affiche l'indicateur de tour"""
    font = pygame.font.SysFont(None, 30)
    if state['game_over']:
        turn_text = ""
    else:
        if state['game_mode'] == "PVP":
            turn_text = f"Player {state['current_player']}'s Turn"
        else:
            turn_text = "Your Turn" if state['current_player'] == 1 else "AI's Turn"
    text = font.render(turn_text, True, (255, 255, 255))
    s = pygame.Surface((WIDTH, 40))
    s.set_alpha(180)
    s.fill((0, 0, 0))
    screen.blit(s, (0, 0))
    screen.blit(text, (10, 5))


def display_endgame_message(message):
    """Affiche le message de fin de partie"""
    font = pygame.font.SysFont(None, 50)
    text = font.render(message, True, (255, 255, 255))
    text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    s = pygame.Surface((WIDTH, 80))
    s.set_alpha(200)
    s.fill((0, 0, 0))
    screen.blit(s, (0, HEIGHT // 2 - 40))
    screen.blit(text, text_rect)
    small_font = pygame.font.SysFont(None, 30)
    restart_text = small_font.render("Press R to restart", True, (255, 255, 255))
    restart_rect = restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50))
    screen.blit(restart_text, restart_rect)


def display_main_menu_with_hover():
    """Affiche le menu principal avec effet hover"""
    screen.blit(background_title, (0, 0))
    title_font = pygame.font.SysFont(None, 70)
    title_text = title_font.render("TIC-TAC-TOE", True, (255, 255, 255))
    title_rect = title_text.get_rect(center=(WIDTH // 2, 80))
    screen.blit(title_text, title_rect)

    button_font = pygame.font.SysFont(None, 40)
    mouse_pos = pygame.mouse.get_pos()

    # Player vs Player
    pvp_text_color = (0, 0, 0) if pygame.Rect(WIDTH // 2 - 100, 190, 200, 50).collidepoint(mouse_pos) else (255, 255, 255)
    pvp_text = button_font.render("1. Player vs Player", True, pvp_text_color)
    pvp_rect = pvp_text.get_rect(center=(WIDTH // 2, 200))
    pygame.draw.rect(screen, (255, 255, 255), pygame.Rect(pvp_rect.x - 20, pvp_rect.y - 10, pvp_rect.width + 40, pvp_rect.height + 20), 3)
    screen.blit(pvp_text, pvp_rect)

    # Player vs Easy AI
    pva_easy_text_color = (0, 0, 0) if pygame.Rect(WIDTH // 2 - 120, 290, 240, 50).collidepoint(mouse_pos) else (255, 255, 255)
    pva_easy_text = button_font.render("2. Player vs Easy AI", True, pva_easy_text_color)
    pva_easy_rect = pva_easy_text.get_rect(center=(WIDTH // 2, 300))
    pygame.draw.rect(screen, (255, 255, 255), pygame.Rect(pva_easy_rect.x - 20, pva_easy_rect.y - 10, pva_easy_rect.width + 40, pva_easy_rect.height + 20), 3)
    screen.blit(pva_easy_text, pva_easy_rect)

    # Player vs Hard AI
    pva_hard_text_color = (0, 0, 0) if pygame.Rect(WIDTH // 2 - 120, 390, 240, 50).collidepoint(mouse_pos) else (255, 255, 255)
    pva_hard_text = button_font.render("3. Player vs Hard AI", True, pva_hard_text_color)
    pva_hard_rect = pva_hard_text.get_rect(center=(WIDTH // 2, 400))
    pygame.draw.rect(screen, (255, 255, 255), pygame.Rect(pva_hard_rect.x - 20, pva_hard_rect.y - 10, pva_hard_rect.width + 40, pva_hard_rect.height + 20), 3)
    screen.blit(pva_hard_text, pva_hard_rect)

    # Quit button
    quit_text_color = (0, 0, 0) if pygame.Rect(WIDTH // 2 - 80, 490, 160, 50).collidepoint(mouse_pos) else (255, 255, 255)
    quit_text = button_font.render("Quit", True, quit_text_color)
    quit_rect = quit_text.get_rect(center=(WIDTH // 2, 500))
    pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(quit_rect.x - 20, quit_rect.y - 10, quit_rect.width + 40, quit_rect.height + 20))
    pygame.draw.rect(screen, (255, 255, 255), pygame.Rect(quit_rect.x - 20, quit_rect.y - 10, quit_rect.width + 40, quit_rect.height + 20), 3)
    screen.blit(quit_text, quit_rect)

    # Instructions
    inst_font = pygame.font.SysFont(None, 25)
    inst_text = inst_font.render("Click or press 1,2,3 or Q", True, (255, 255, 255))
    inst_rect = inst_text.get_rect(center=(WIDTH // 2, 450))
    screen.blit(inst_text, inst_rect)

    pygame.display.update()
    return pvp_rect, pva_easy_rect, pva_hard_rect, quit_rect


# ===== FONCTIONS DE LOGIQUE DE JEU =====

def get_cell_from_click(pos):
    """Retourne les coordonnées de la cellule cliquée"""
    mouse_x, mouse_y = pos
    y = mouse_y // (HEIGHT // 3)
    x = mouse_x // (WIDTH // 3)
    return x, y


def check_winner(board):
    """Vérifie s'il y a un gagnant"""
    # Lignes
    for y in range(3):
        if board[y][0] == board[y][1] == board[y][2] and board[y][0] is not None:
            return board[y][0]
    # Colonnes
    for x in range(3):
        if board[0][x] == board[1][x] == board[2][x] and board[0][x] is not None:
            return board[0][x]
    # Diagonales
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None:
        return board[0][2]
    return None


def is_board_full(board):
    """Vérifie si le plateau est plein"""
    return all(board[y][x] is not None for y in range(3) for x in range(3))


def perform_ai_turn(state):
    """Effectue le tour de l'IA"""
    pygame.time.wait(500)
    if state['ia_type'] == "easy":
        move = get_easy_ai_move(state['board'])
    else:
        move = get_hard_ai_move(state['board'])
    
    if move:
        x, y = move
        state['board'][y][x] = state['current_player']
        screen.fill(BG_COLOR)
        draw_grid_lines()
        draw_board_symbols(state['board'])
        display_turn_indicator(state)
        pygame.display.update()
        
        state['winner'] = check_winner(state['board'])
        if state['winner']:
            state['game_over'] = True
            message = "You win!" if state['winner'] == 1 else "AI wins"
            display_endgame_message(message)
            pygame.display.update()
        elif is_board_full(state['board']):
            state['game_over'] = True
            display_endgame_message("Draw!")
            pygame.display.update()
        else:
            state['current_player'] = 1
            display_turn_indicator(state)
            pygame.display.update()


def handle_player_move(state, pos):
    """Gère le coup d'un joueur"""
    x, y = get_cell_from_click(pos)
    
    if state['board'][y][x] is None:
        state['board'][y][x] = state['current_player']
        screen.fill(BG_COLOR)
        draw_grid_lines()
        draw_board_symbols(state['board'])
        display_turn_indicator(state)
        pygame.display.update()
        
        state['winner'] = check_winner(state['board'])
        if state['winner']:
            state['game_over'] = True
            if state['game_mode'] == "PVP":
                display_endgame_message(f"Player {state['winner']} wins!")
            else:
                message = "You win!" if state['winner'] == 1 else "AI wins"
                display_endgame_message(message)
            pygame.display.update()
        elif is_board_full(state['board']):
            state['game_over'] = True
            display_endgame_message("Draw!")
            pygame.display.update()
        else:
            state['current_player'] = 2 if state['current_player'] == 1 else 1
            if state['game_mode'] == "PVA" and state['current_player'] == 2 and not state['game_over']:
                perform_ai_turn(state)


def handle_menu_click(state, pos, buttons):
    """Gère les clics dans le menu"""
    pvp_button, pva_easy_button, pva_hard_button, quit_button = buttons
    
    if pvp_button.collidepoint(pos):
        state['game_mode'] = "PVP"
        reset_game_state(state)
        return True
    elif pva_easy_button.collidepoint(pos):
        state['game_mode'] = "PVA"
        state['ia_type'] = "easy"
        reset_game_state(state)
        return True
    elif pva_hard_button.collidepoint(pos):
        state['game_mode'] = "PVA"
        state['ia_type'] = "hard"
        reset_game_state(state)
        return True
    elif quit_button.collidepoint(pos):
        return False
    return True


def handle_menu_keypress(state, key):
    """Gère les touches dans le menu"""
    if key == pygame.K_1:
        state['game_mode'] = "PVP"
        reset_game_state(state)
        return True
    elif key == pygame.K_2:
        state['game_mode'] = "PVA"
        state['ia_type'] = "easy"
        reset_game_state(state)
        return True
    elif key == pygame.K_3:
        state['game_mode'] = "PVA"
        state['ia_type'] = "hard"
        reset_game_state(state)
        return True
    elif key == pygame.K_q:
        return False
    return True


# ===== BOUCLE PRINCIPALE =====

def main():
    """Fonction principale du jeu"""
    state = create_game_state()
    buttons = display_main_menu_with_hover()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if state['game_mode'] is None:
                # Menu principal
                buttons = display_main_menu_with_hover()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    running = handle_menu_click(state, pos, buttons)
                
                if event.type == pygame.KEYDOWN:
                    running = handle_menu_keypress(state, event.key)

            else:
                # En jeu
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        state['game_mode'] = None
                        buttons = display_main_menu_with_hover()
                    elif event.key == pygame.K_r:
                        reset_game_state(state)

                if event.type == pygame.MOUSEBUTTONDOWN and not state['game_over']:
                    if state['game_mode'] == "PVA" and state['current_player'] == 2:
                        continue
                    handle_player_move(state, pygame.mouse.get_pos())

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()