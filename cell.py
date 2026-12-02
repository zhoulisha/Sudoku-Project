
import pygame


class Cell:
    def __init__(self, value, row, col, screen):
        self.value = value
        self.original = value
        self.row = row
        self.col = col
        self.screen = screen
        self.sketched_value = 0
        self.selected = False
        self.width = 60
        self.height = 60

    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value

    def draw(self):
        rect = pygame.Rect(
            self.col * self.width,
            self.row * self.height,
            self.width,
            self.height
        )

        if self.original:
            color = (225, 239, 247)
        else:
            color = (255, 255, 255)

        pygame.draw.rect(self.screen, color, rect)

        if self.value:
            font = pygame.font.Font(None, 38)

            if self.original:
                text_color = (20, 30, 45)
            else:
                text_color = (25, 90, 155)

            text = font.render(
                str(self.value), True, text_color
            )

            self.screen.blit(
                text, text.get_rect(center=rect.center)
            )

        if self.sketched_value:
            font = pygame.font.Font(None, 23)
            text = font.render(
                str(self.sketched_value),
                True,
                (115, 115, 115)
            )

            self.screen.blit(
                text, (rect.x + 5, rect.y + 4)
            )

        if self.selected:
            pygame.draw.rect(
                self.screen,
                (210, 40, 40),
                rect.inflate(-6, -6),
                3
            )
