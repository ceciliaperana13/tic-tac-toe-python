import pygame
import sys
import random

pygame.init()

# ressources graphiques
WIDTH = 600
HEIGHT = 600
LINE_WIDTH = 10
LINE_COLOR = (255, 255, 255)
BG_COLOR = (23, 145, 135)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic-Tac-Toe")

# --- Image de fond pour le menu ---
background_title = pygame.image.load("./ressources/unnamed2.webp")
background_title = pygame.transform.scale(background_title, (WIDTH, HEIGHT))

# --- Variables globales ---
board = [[None]*3 for _ in range(3)]
current_player = 1  # 1 = X (joueur), 2 = O (IA)
game_over = False
winner = None
game_mode = None  # None = menu, "PVP", "PVA"
IA_TYPE = "easy"  # "easy" ou "hard"


# --- Fonctions IA -----------


def get_easy_ai_move(board):
    empty_cells = [(x,y) for y in range(3) for x in range(3) if board[y][x] is None]
    return random.choice(empty_cells) if empty_cells else None

def get_hard_ai_minimax_move(board):
    """Minimax pour IA difficile"""
    def check_winner_internal(board_state):
        for y in range(3):
            if board_state[y][0]==board_state[y][1]==board_state[y][2] and board_state[y][0] is not None: return board_state[y][0]
        for x in range(3):
            if board_state[0][x]==board_state[1][x]==board_state[2][x] and board_state[0][x] is not None: return board_state[0][x]
        if board_state[0][0]==board_state[1][1]==board_state[2][2] and board_state[0][0] is not None: return board_state[0][0]
        if board_state[0][2]==board_state[1][1]==board_state[2][0] and board_state[0][2] is not None: return board_state[0][2]
        return None

    def empty_cells(board_state):
        return [(x,y) for y in range(3) for x in range(3) if board_state[y][x] is None]

    def minimax(board_state, is_max):
        winner_internal = check_winner_internal(board_state)
        if winner_internal==2: return 1
        if winner_internal==1: return -1
        if not empty_cells(board_state): return 0

        if is_max:
            score=-float('inf')
            for x,y in empty_cells(board_state):
                board_state[y][x]=2
                score=max(score,minimax(board_state,False))
                board_state[y][x]=None
                if score==1: break
            return score
        else:
            score=float('inf')
            for x,y in empty_cells(board_state):
                board_state[y][x]=1
                score=min(score,minimax(board_state,True))
                board_state[y][x]=None
                if score==-1: break
            return score

    empty = empty_cells(board)
    if not empty: return None

    best_score=-float('inf')
    best_move=random.choice(empty)
    for x,y in empty:
        board[y][x]=2
        score=minimax(board,False)
        board[y][x]=None
        if score>best_score:
            best_score=score
            best_move=(x,y)
            if best_score==1: break
    return best_move
#revoire IA difficile revalariser les note de ligne
def get_hard_ai_move(board):
    """IA difficile avec blocage et centre premier tour"""
    lines = [
        [(0,0),(1,0),(2,0)], [(0,1),(1,1),(2,1)], [(0,2),(1,2),(2,2)],  # Colonnes
        [(0,0),(0,1),(0,2)], [(1,0),(1,1),(1,2)], [(2,0),(2,1),(2,2)],  # Lignes
        [(0,0),(1,1),(2,2)], [(0,2),(1,1),(2,0)]                        # Diagonales
    ]

    # Prendre centre si premier tour du joueur
    total_symbols = sum(1 for y in range(3) for x in range(3) if board[y][x] is not None)
    if total_symbols == 1 and board[1][1] is None:
        return (1,1)

    #  Vérifier si IA peut gagner
    for line in lines:
        values = [board[y][x] for x,y in line]
        if values.count(2) == 2 and values.count(None) == 1:
            index = values.index(None)
            x,y = line[index]
            return (x,y)

    #  Bloquer le joueur
    for line in lines:
        values = [board[y][x] for x,y in line] #
        if values.count(1) == 2 and values.count(None) == 1:
            index = values.index(None)
            x,y = line[index]
            return (x,y)

    #  Sinon utiliser Minimax
    return get_hard_ai_minimax_move(board)


# --- Fonctions affichage ----


def draw_grid_lines():
    pygame.draw.line(screen, LINE_COLOR, (0, HEIGHT//3), (WIDTH, HEIGHT//3), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (0, 2*HEIGHT//3), (WIDTH, 2*HEIGHT//3), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (WIDTH//3,0), (WIDTH//3, HEIGHT), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (2*WIDTH//3,0), (2*WIDTH//3, HEIGHT), LINE_WIDTH)

def draw_board_symbols():
    font = pygame.font.SysFont(None, 100)
    for y in range(3):
        for x in range(3):
            player = board[y][x]
            if player is not None:
                color = RED if player==1 else BLUE
                symbol = "X" if player==1 else "O"
                text = font.render(symbol, True, color)
                draw_x = x*(WIDTH//3) + (WIDTH//6) - text.get_width()//2
                draw_y = y*(HEIGHT//3) + (HEIGHT//6) - text.get_height()//2
                screen.blit(text, (draw_x, draw_y))

def get_cell_coordinates_from_click(pos):
    mouse_x, mouse_y = pos
    y = mouse_y // (HEIGHT // 3)
    x = mouse_x // (WIDTH // 3)
    return x, y

def check_winner():
    # Lignes
    for y in range(3):
        if board[y][0]==board[y][1]==board[y][2] and board[y][0] is not None:
            return board[y][0]
    # Colonnes
    for x in range(3):
        if board[0][x]==board[1][x]==board[2][x] and board[0][x] is not None:
            return board[0][x]
    # Diagonales
    if board[0][0]==board[1][1]==board[2][2] and board[0][0] is not None:
        return board[0][0]
    if board[0][2]==board[1][1]==board[2][0] and board[0][2] is not None:
        return board[0][2]
    return None

def is_board_full():
    return all(board[y][x] is not None for y in range(3) for x in range(3))

def display_endgame_message(message):
    font = pygame.font.SysFont(None,50)
    text=font.render(message, True, (255,255,255))
    text_rect=text.get_rect(center=(WIDTH//2, HEIGHT//2))
    s=pygame.Surface((WIDTH,80))
    s.set_alpha(200)
    s.fill((0,0,0))
    screen.blit(s,(0, HEIGHT//2-40))
    screen.blit(text,text_rect)
    small_font=pygame.font.SysFont(None,30)
    restart_text=small_font.render("Press R to restart", True,(255,255,255))
    restart_rect=restart_text.get_rect(center=(WIDTH//2, HEIGHT//2+50))
    screen.blit(restart_text,restart_rect)

def display_turn_indicator():
    font = pygame.font.SysFont(None, 30)
    if game_over:
        turn_text = ""
    else:
        if game_mode == "PVP":
            turn_text = f"Player {current_player}'s Turn"
        else:
            turn_text = "Your Turn" if current_player == 1 else "AI's Turn"
    text = font.render(turn_text, True, (255, 255, 255))
    s = pygame.Surface((WIDTH, 40))
    s.set_alpha(180)
    s.fill((0, 0, 0))
    screen.blit(s, (0, 0))
    screen.blit(text, (10, 5))


# --- Menu principal ---------


def display_main_menu_with_hover():
    screen.blit(background_title, (0, 0))
    title_font = pygame.font.SysFont(None, 70)
    title_text = title_font.render("TIC-TAC-TOE", True, (255, 255, 255))
    title_rect = title_text.get_rect(center=(WIDTH // 2, 80))
    screen.blit(title_text, title_rect)

    button_font = pygame.font.SysFont(None, 40)
    mouse_pos = pygame.mouse.get_pos()

    # --- Player vs Player ---
    pvp_text_color = (0,0,0) if pygame.Rect(WIDTH//2 - 100, 190, 200, 50).collidepoint(mouse_pos) else (255,255,255)
    pvp_text = button_font.render("1. Player vs Player", True, pvp_text_color)
    pvp_rect = pvp_text.get_rect(center=(WIDTH//2, 200))
    pygame.draw.rect(screen, (255,255,255), pygame.Rect(pvp_rect.x-20, pvp_rect.y-10, pvp_rect.width+40, pvp_rect.height+20), 3)
    screen.blit(pvp_text, pvp_rect)

    # --- Player vs Easy AI ---
    pva_easy_text_color = (0,0,0) if pygame.Rect(WIDTH//2 - 120, 290, 240, 50).collidepoint(mouse_pos) else (255,255,255)
    pva_easy_text = button_font.render("2. Player vs Easy AI", True, pva_easy_text_color)
    pva_easy_rect = pva_easy_text.get_rect(center=(WIDTH//2, 300))
    pygame.draw.rect(screen, (255,255,255), pygame.Rect(pva_easy_rect.x-20, pva_easy_rect.y-10, pva_easy_rect.width+40, pva_easy_rect.height+20), 3)
    screen.blit(pva_easy_text, pva_easy_rect)

    # --- Player vs Hard AI ---
    pva_hard_text_color = (0,0,0) if pygame.Rect(WIDTH//2 - 120, 390, 240, 50).collidepoint(mouse_pos) else (255,255,255)
    pva_hard_text = button_font.render("3. Player vs Hard AI", True, pva_hard_text_color)
    pva_hard_rect = pva_hard_text.get_rect(center=(WIDTH//2, 400))
    pygame.draw.rect(screen, (255,255,255), pygame.Rect(pva_hard_rect.x-20, pva_hard_rect.y-10, pva_hard_rect.width+40, pva_hard_rect.height+20), 3)
    screen.blit(pva_hard_text, pva_hard_rect)

    # --- Quit button in RED ---
    quit_text_color = (0,0,0) if pygame.Rect(WIDTH//2 - 80, 490, 160, 50).collidepoint(mouse_pos) else (255,255,255)
    quit_text = button_font.render("Q. Quit", True, quit_text_color)
    quit_rect = quit_text.get_rect(center=(WIDTH//2, 500))
    pygame.draw.rect(screen, (255,0,0), pygame.Rect(quit_rect.x-20, quit_rect.y-10, quit_rect.width+40, quit_rect.height+20))
    pygame.draw.rect(screen, (255,255,255), pygame.Rect(quit_rect.x-20, quit_rect.y-10, quit_rect.width+40, quit_rect.height+20), 3)
    screen.blit(quit_text, quit_rect)

    # Instructions
    inst_font = pygame.font.SysFont(None, 25)
    inst_text = inst_font.render("Click or press 1,2,3 or Q", True, (255,255,255))
    inst_rect = inst_text.get_rect(center=(WIDTH//2, 450))
    screen.blit(inst_text, inst_rect)

    pygame.display.update()
    return pvp_rect, pva_easy_rect, pva_hard_rect, quit_rect

def reset_game():
    global board, current_player, game_over, winner
    board=[[None]*3 for _ in range(3)]
    current_player=1
    game_over=False
    winner=None
    screen.fill(BG_COLOR)
    draw_grid_lines()
    display_turn_indicator()
    pygame.display.update()

def perform_ai_turn():
    global current_player, game_over, winner
    pygame.time.wait(500)
    if IA_TYPE=="easy":
        move = get_easy_ai_move(board)
    else:
        move = get_hard_ai_move(board)
    if move:
        x,y = move
        board[y][x]=current_player
        screen.fill(BG_COLOR)
        draw_grid_lines()
        draw_board_symbols()
        display_turn_indicator()
        pygame.display.update()
        winner=check_winner()
        if winner:
            game_over=True
            message="You win!" if winner==1 else "AI wins"
            display_endgame_message(message)
            pygame.display.update()
        elif is_board_full():
            game_over=True
            display_endgame_message("Draw!")
            pygame.display.update()
        else:
            current_player=1
            display_turn_indicator()
            pygame.display.update()


# --- Boucle principale ------


pvp_button, pva_easy_button, pva_hard_button, quit_button = display_main_menu_with_hover()
running = True

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False

        if game_mode is None:
            # Menu
            pvp_button, pva_easy_button, pva_hard_button, quit_button = display_main_menu_with_hover()
            if event.type==pygame.MOUSEBUTTONDOWN:
                pos=pygame.mouse.get_pos()
                if pvp_button.collidepoint(pos):
                    game_mode="PVP"
                    reset_game()
                elif pva_easy_button.collidepoint(pos):
                    game_mode="PVA"
                    IA_TYPE="easy"
                    reset_game()
                elif pva_hard_button.collidepoint(pos):
                    game_mode="PVA"
                    IA_TYPE="hard"
                    reset_game()
                elif quit_button.collidepoint(pos):
                    running=False
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_1:
                    game_mode="PVP"
                    reset_game()
                elif event.key==pygame.K_2:
                    game_mode="PVA"
                    IA_TYPE="easy"
                    reset_game()
                elif event.key==pygame.K_3:
                    game_mode="PVA"
                    IA_TYPE="hard"
                    reset_game()
                elif event.key==pygame.K_q:
                    running=False

        else:
            # ESC pour revenir au menu
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_ESCAPE:
                    game_mode=None
                    pvp_button, pva_easy_button, pva_hard_button, quit_button = display_main_menu_with_hover()
                elif event.key==pygame.K_r:
                    reset_game()

            if event.type==pygame.MOUSEBUTTONDOWN and not game_over:
                if game_mode=="PVA" and current_player==2: continue
                pos=pygame.mouse.get_pos()
                x,y=get_cell_coordinates_from_click(pos)
                if board[y][x] is None:
                    board[y][x]=current_player
                    screen.fill(BG_COLOR)
                    draw_grid_lines()
                    draw_board_symbols()
                    display_turn_indicator()
                    pygame.display.update()
                    winner=check_winner()
                    if winner:
                        game_over=True
                        if game_mode=="PVP":
                            display_endgame_message(f"Player {winner} wins!")
                        else:
                            message="You win!" if winner==1 else "AI wins"
                            display_endgame_message(message)
                        pygame.display.update()
                    elif is_board_full():
                        game_over=True
                        display_endgame_message("Draw!")
                        pygame.display.update()
                    else:
                        current_player=2 if current_player==1 else 1
                        if game_mode=="PVA" and current_player==2 and not game_over:
                            perform_ai_turn()

pygame.quit()
sys.exit()
