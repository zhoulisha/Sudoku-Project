import sys
import pygame

#default constants
SCREEN_HEIGHT = 600
SCREEN_WIDTH = 540
BOARD_HEIGHT = 540
BOARD_WIDTH = 540

BG_COLOR = (255, 228, 235) # pinkish color

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    pygame.display.set_caption("Sudoku")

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