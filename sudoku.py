# sudoku.py
# this is where the main function will be!!
import pygame, sys
from sudoku_generator import *

WIDTH = 450
HEIGHT = 550
BOARD_WIDTH = 450
BOARD_HEIGHT = 450

BACKGROUND = (240, 240, 240)
MAIN_COLOR = (30, 120, 180)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
FONT = "Comic Sans MS"

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku")


def draw_button(screen, text, x, y, w, h=50):
    rect = pygame.Rect((x - w / 2), (y - h / 2), w, h)
    pygame.draw.rect(screen, WHITE, rect, border_radius=10)
    pygame.draw.rect(screen, BLACK, rect, 2, border_radius=10)

    font = pygame.font.SysFont(FONT, 30)
    text_surface = font.render(text, True, BLACK)
    text_rectangle = text_surface.get_rect(center=rect.center)

    screen.blit(text_surface, text_rectangle)
    return rect


def draw_start_game(screen):
    screen.fill(BACKGROUND)

    start_title_surface = pygame.font.SysFont(FONT, 100, bold=True).render("Sudoku", True, BLACK)
    start_title_rectangle = start_title_surface.get_rect(center=(WIDTH // 2, 200))
    screen.blit(start_title_surface, start_title_rectangle)

    start_subtitle_surface = pygame.font.SysFont(FONT, 50).render("Select Game Mode", True, BLACK)
    start_subtitle_rectangle = start_subtitle_surface.get_rect(center=(WIDTH // 2, 300))
    screen.blit(start_subtitle_surface, start_subtitle_rectangle)

    easy_button = draw_button(screen, "Easy", WIDTH // 2, 360, 200, 50)
    medium_button = draw_button(screen, "Medium", WIDTH // 2, 430, 200, 50)
    hard_button = draw_button(screen, "Hard", WIDTH // 2, 500, 200, 50)

    pygame.display.update()
    return easy_button, medium_button, hard_button


def draw_game_over(screen):
    screen.fill(BACKGROUND)

    lose_title_surface = pygame.font.SysFont(FONT, 90, bold=True).render("Game Over!", True, BLACK)
    lose_title_rectangle = lose_title_surface.get_rect(center=(WIDTH // 2, 200))
    screen.blit(lose_title_surface, lose_title_rectangle)
    restart_button = draw_button(screen, "Restart", WIDTH // 2, 380, 250, 50)

    pygame.display.update()
    return restart_button


def draw_game_win(screen):
    screen.fill(BACKGROUND)

    win_title_surface = pygame.font.SysFont(FONT, 90, bold=True).render("You Won!", True, BLACK)
    win_title_rectangle = win_title_surface.get_rect(center=(WIDTH // 2, 200))
    screen.blit(win_title_surface, win_title_rectangle)
    restart_button = draw_button(screen, "Restart", WIDTH // 2, 380, 250, 50)

    pygame.display.update()
    return restart_button


def draw_game_in_prog(screen):
    reset_button = draw_button(screen, "Reset", 75, 500, 120, 45)
    restart_button = draw_button(screen, "Restart", 225, 500, 120, 45)
    exit_button = draw_button(screen, "Exit", 375, 500, 120, 45)
    return reset_button, restart_button, exit_button


def main(screen):
    selecting = True
    removed_cells = 0

    while selecting:
        easy_button, medium_button, hard_button = draw_start_game(screen)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if easy_button.collidepoint(event.pos):
                    removed_cells = 30
                    selecting = False
                elif medium_button.collidepoint(event.pos):
                    removed_cells = 40
                    selecting = False
                elif hard_button.collidepoint(event.pos):
                    removed_cells = 50
                    selecting = False

    board = Board(BOARD_WIDTH, BOARD_HEIGHT, screen, removed_cells)
    board.draw()

    while True:
        screen.fill(BACKGROUND)
        board.draw()
        reset_button, restart_button, exit_button = draw_game_in_prog(screen)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                x, y = event.pos
                if y <= BOARD_HEIGHT:
                    clicked = board.click(x, y)
                    if clicked:
                        row, col = clicked
                        board.select(row, col)
                else:
                    if reset_button.collidepoint(event.pos):
                        board.reset_to_original()
                    elif restart_button.collidepoint(event.pos):
                        return main(screen)
                    elif exit_button.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()

            if event.type == pygame.KEYDOWN:
                if pygame.K_1 <= event.key <= pygame.K_9:
                    value = event.key - pygame.K_0
                    board.sketch(value)

                elif event.key == pygame.K_BACKSPACE:
                    board.clear()

                elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                    board.place_number()

                row, col = board.position
                if event.key == pygame.K_UP:
                    row = max(0, row - 1)
                elif event.key == pygame.K_DOWN:
                    row = min(8, row + 1)
                elif event.key == pygame.K_LEFT:
                    col = max(0, col - 1)
                elif event.key == pygame.K_RIGHT:
                    col = min(8, col + 1)
                if (row, col) != board.position:
                    board.select(row, col)

        if board.is_full():
            if board.check_board():
                restart_button = draw_game_win(screen)
            else:
                restart_button = draw_game_over(screen)

            pygame.display.update()
            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        if restart_button.collidepoint(event.pos):
                            return main(screen)


if __name__ == "__main__":
    main(screen)