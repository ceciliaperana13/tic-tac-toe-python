import pygame
import sys
import players
pygame.init()

WIDTH = 500
HEIGHT = 500
LINE_WIDTH = 10
LINE_COLOR = (255, 255, 255)
BG_COLOR = (23, 145, 135)
RED = (255, 0, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("tic-tac-toe")
screen.fill(BG_COLOR)

board = [[None]*3 for _ in range(3)]
current_player = "X"

def draw_lines():
    # Lignes horizontales
    pygame.draw.line(screen, LINE_COLOR, (0, HEIGHT // 3), (WIDTH, HEIGHT // 3), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (0, 2 * HEIGHT // 3), (WIDTH, 2 * HEIGHT // 3), LINE_WIDTH)
    # Lignes verticales
    pygame.draw.line(screen, LINE_COLOR, (WIDTH // 3, 0), (WIDTH // 3, HEIGHT), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (2 * WIDTH // 3, 0), (2 * WIDTH // 3, HEIGHT), LINE_WIDTH)

def draw_symbols():
    font = pygame.font.SysFont(None, 100)
    for row in range(3):
        for col in range(3):
            symbol = board[row][col]
            if symbol is not None:
                text = font.render(symbol, True, RED)
                x = col * (WIDTH // 3) + (WIDTH // 6) - text.get_width() // 2
                y = row * (HEIGHT // 3) + (HEIGHT // 6) - text.get_height() // 2
                screen.blit(text, (x, y))

def get_clicked_cell(pos):
    x, y = pos
    row = y // (HEIGHT // 3)
    col = x // (WIDTH // 3)
    return row, col

draw_lines()
pygame.display.update()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            row, col = get_clicked_cell(event.pos)
            if board[row][col] is None:
                board[row][col] = current_player
                current_player = "O" if current_player == "X" else "X"
                screen.fill(BG_COLOR)
                draw_lines()
                draw_symbols()
                pygame.display.update()

pygame.quit()
sys.exit()
