import sys
import pygame
from board import Board

#default constants
SCREEN_HEIGHT, SCREEN_WIDTH = 600, 540
BOARD_HEIGHT, BOARD_WIDTH = 540, 540
BUTTON_HEIGHT, BUTTON_WIDTH = 45, 140
TEXT_COLOR = (255, 255, 255)
BUTTON_COLOR = (91, 91, 91)
BUTTON_TEXT_COLOR = (255, 255, 255)


BACKGROUND_COLOR = (201, 193, 159) # #C9C19F tannish background

#welcome screen
def draw_welcome(screen):
    '''draws title and subtitles'''

    text_render("Welcome to Sudoku", TEXT_COLOR, 60, (SCREEN_WIDTH // 2, 180), screen)
    text_render("Select Game Mode", TEXT_COLOR, 40, (SCREEN_WIDTH // 2, 300), screen)

def text_render(text, color, size, pos, screen):
    '''puts text centered at pos'''

    font = pygame.font.Font(None, size)
    surf = font.render(str(text), True, color)
    screen.blit(surf, surf.get_rect(center=pos))

#clickable buttons
class Button:
    '''creates buttons and positions'''
    def __init__(self, x, y, text, screen):
        self.rect = pygame.Rect(x, y, BUTTON_WIDTH, BUTTON_HEIGHT)
        self.text = text
        self.screen = screen

    def draw(self):
        pygame.draw.rect(self.screen, BUTTON_COLOR, self.rect, border_radius=8)
        text_render(self.text, BUTTON_TEXT_COLOR, 32, self.rect.center, self.screen)

    def clickable(self, pos):
        return self.rect.collidepoint(pos)

def main():
    '''sets up the game and allows to quit'''
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    pygame.display.set_caption("Sudoku")

    #start screen buttons
    easy_button = Button(30, 380, "EASY", screen)
    medium_button = Button(200, 380, "MEDIUM", screen)
    hard_button = Button(370, 380, "HARD", screen)
    difficulty_buttons = {"easy": easy_button, "medium": medium_button, "hard": hard_button}

    #states
    game_menu = True
    game_running = True
    board = None

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            #start screen: pick a difficulty
            if game_menu and event.type == pygame.MOUSEBUTTONDOWN:
                for difficulty, button in difficulty_buttons.items():
                    if button.clickable(event.pos):
                        board = Board(BOARD_WIDTH, BOARD_HEIGHT, screen, difficulty)
                        game_menu = False
                        game_running = True
 
        screen.fill(BACKGROUND_COLOR)
        if game_menu:
            draw_welcome(screen)
            for button in difficulty_buttons.values():
                button.draw()
        elif game_running:
            board.draw()

        pygame.display.update()
        clock.tick(60)

if __name__ == "__main__":
    main()