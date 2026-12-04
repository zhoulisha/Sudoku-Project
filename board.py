import pygame
from sudoku_generator import SudokuGenerator

class Board:
    """Represents the sudoku board. A 9x9 grid of cells plus logic for playing"""

    def __init__(self, width, height, screen, difficulty):
        """Creates a board for the chosen difficulty.
        Stores the settings, generates the puzzle, and builds the 81 cells"""
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.selected = None        # no cell is selected until the player clicks one
        if difficulty == "easy":
            self.removed_cells = 30
        elif difficulty == "medium":
            self.removed_cells = 40
        elif difficulty == "hard":
            self.removed_cells = 50
        gen = SudokuGenerator(9, self.removed_cells)
        gen.fill_values()
        # copies every row so removing cells later doesn't erase the solution
        self.solution = [row[:] for row in gen.get_board()]
        gen.remove_cells()
        self.board = gen.get_board()

    def draw(self):
        """Draw the grid lines and every cell"""
        pass

    def select(self, row, col):
        """Mark the cell at (row, col) as selected cell"""
        pass

    def click(self, x, y):
        """Return the (row,col) of clicked cell, or None if (x,y) outside the board"""
        pass

    def clear(self):
        """Clears the selected cells value and sketch only if player has filled it in"""
        if self.selected is not None and self.selected.editable:
            self.selected.set_cell_value(0)
            self.selected.set_sketched_value(0)

    def sketch(self, value):
        """Set the chosen cells sketched value if it is editable"""
        if self.selected is not None and self.selected.editable:
            self.selected.set_sketched_value(value)

    def place_number(self, value):
        """Set the chosen cells value if it is editable"""
        if self.selected is not None and self.selected.editable:
            self.selected.set_cell_value(value)

    def reset_to_original(self):
        """Resets every cell the player filled in back to empty"""
        for row in self.cells:
            for cell in row:
                if cell.editable:
                    cell.set_cell_value(0)
                    cell.set_sketched_value(0)

    def is_full(self):
        """Return True if no cell is empty, otherwise False"""
        for row in self.cells:
            for cell in row:
                if cell.value == 0:
                    return False
        return True

    def update_board(self):
        """Copy every cell value into the 2D board list"""
        for row in range(9):
            for col in range(9):
                self.board[row][col] = self.cells[row][col].value

    def find_empty(self):
        """Return the (row, col) of the first empty cell, or None if no empty cell"""
        for row in range(9):
            for col in range(9):
                if self.cells[row][col].value == 0:
                    return (row, col)
        return None

    def check_board(self):
        """Return True if every row, column and 3x3 box contains 1-9 exactly once"""
        self.update_board()
        # all 9 rows must have the numbers 1-9 w/ no repeats
        for row in self.board:
            if sorted(row) != [1,2,3,4,5,6,7,8,9]:
                return False
        # same test for the columns but first a column has to be gathered from each row
        for col in range(9):
            column = [self.board[row][col] for row in range(9)]
            if sorted(column) != [1,2,3,4,5,6,7,8,9]:
                return False
        # same test for each 3x3 box. Boxes built by stepping by 3, landing on each box's top left corner and going 3 over and 3 down
        for start_row in range(0, 9, 3):
            for start_col in range(0, 9, 3):
                box = []
                for r in range(start_row, start_row + 3):
                    for c in range(start_col, start_col + 3):
                        box.append(self.board[r][c])
                if sorted(box) != [1,2,3,4,5,6,7,8,9]:
                    return False
        return True

