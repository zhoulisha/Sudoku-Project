import sys
import pygame

#default constants
SCREEN_HEIGHT, SCREEN_WIDTH = 600, 540
BOARD_HEIGHT, BOARD_WIDTH = 540, 540
BUTTON_HEIGHT, BUTTON_WIDTH = 45, 140

BG_COLOR = (201, 193, 159) # #C9C19F tannish background

def main():
    #initializes the window
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    pygame.display.set_caption("Sudoku")

    #start screen buttons


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
 
        screen.fill(BG_COLOR)
        pygame.display.update()
        clock.tick(60)

if __name__ == "__main__":
    main()