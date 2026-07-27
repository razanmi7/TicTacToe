import pygame
import sys

pygame.init()


WINDOW_SIZE = 300
GRID_SIZE = 100
LINE_WIDTH = 5
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LINE_COLOR = (0, 0, 0)


screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
pygame.display.set_caption('Tic Tac Toe')

game_board = [['' for _ in range(3)] for _ in range(3)]
current_player = 'X'
game_over = False


def check_win(board, player):
   
    for i in range(3):
        if all(board[i][j] == player for j in range(3)) or all(board[j][i] == player for j in range(3)):
            return True

    if all(board[i][i] == player for i in range(3)) or all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def draw_line():

    for x in range(GRID_SIZE, WINDOW_SIZE, GRID_SIZE):
        pygame.draw.line(screen, LINE_COLOR, (x, 0), (x, WINDOW_SIZE), LINE_WIDTH)
    for y in range(GRID_SIZE, WINDOW_SIZE, GRID_SIZE):
        pygame.draw.line(screen, LINE_COLOR, (0, y), (WINDOW_SIZE, y), LINE_WIDTH)

def draw_X(row, col):
    start_x = col * GRID_SIZE
    start_y = row * GRID_SIZE
    end_x = start_x + GRID_SIZE
    end_y = start_y + GRID_SIZE
    pygame.draw.line(screen, LINE_COLOR, (start_x + 20, start_y + 20), (end_x - 20, end_y - 20), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (start_x + 20, end_y - 20), (end_x - 20, start_y + 20), LINE_WIDTH)

def draw_O(row, col):
    center_x = col * GRID_SIZE + GRID_SIZE // 2
    center_y = row * GRID_SIZE + GRID_SIZE // 2
    radius = GRID_SIZE // 2 - 20
    pygame.draw.circle(screen, LINE_COLOR, (center_x, center_y), radius, LINE_WIDTH)

def is_space_free(board, row, col):
    return board[row][col] == ''

def is_board_full(board):
    return all(cell != '' for row in board for cell in row)

def minimax(board, depth, is_maximizing):
    if check_win(board, 'O'):
        return 10 - depth
    if check_win(board, 'X'):
        return depth - 10
    if is_board_full(board):
        return 0

    if is_maximizing:
        best_score = float('-inf')
        for row in range(3):
            for col in range(3):
                if is_space_free(board, row, col):
                    board[row][col] = 'O'
                    score = minimax(board, depth + 1, False)
                    board[row][col] = ''
                    best_score = max(best_score, score)
        return best_score
    else:
        best_score = float('inf')
        for row in range(3):
            for col in range(3):
                if is_space_free(board, row, col):
                    board[row][col] = 'X'
                    score = minimax(board, depth + 1, True)
                    board[row][col] = ''
                    best_score = min(best_score, score)
        return best_score

def find_best_move(board):
    best_score = float('-inf')
    best_move = None
    for row in range(3):
        for col in range(3):
            if is_space_free(board, row, col):
                board[row][col] = 'O'
                score = minimax(board, 0, False)
                board[row][col] = ''
                if score > best_score:
                    best_score = score
                    best_move = (row, col)
    return best_move


running = True
while running:
    screen.fill(WHITE)
    draw_line()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if not game_over and current_player == 'X' and event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            row, col = y // GRID_SIZE, x // GRID_SIZE
            if is_space_free(game_board, row, col):
                game_board[row][col] = 'X'
                if check_win(game_board, 'X'):
                    print("Player X Wins!")
                    game_over = True
                elif is_board_full(game_board):
                    print("It's a draw!")
                    game_over = True
                else:
                    current_player = 'O'

        if not game_over and current_player == 'O':
            move = find_best_move(game_board)
            if move:
                row, col = move
                game_board[row][col] = 'O'
                if check_win(game_board, 'O'):
                    print("AI Wins!")
                    game_over = True
                elif is_board_full(game_board):
                    print("It's a draw!")
                    game_over = True
                else:
                    current_player = 'X'

    for row in range(3):
        for col in range(3):
            if game_board[row][col] == 'X':
                draw_X(row, col)
            elif game_board[row][col] == 'O':
                draw_O(row, col)

    pygame.display.flip()

pygame.quit()
sys.exit()
