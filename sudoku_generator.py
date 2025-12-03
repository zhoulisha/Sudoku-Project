import math, random, pygame

"""
This was adapted from a GeeksforGeeks article "Program for Sudoku Generator" by Aarti_Rathi and Ankur Trisal
https://www.geeksforgeeks.org/program-sudoku-generator/

"""
BOARD_SIZE = 9
SQUARE_SIZE = 50

class SudokuGenerator:
    '''
	create a sudoku board - initialize class variables and set up the 2D board
	This should initialize:
	self.row_length		- the length of each row
	self.removed_cells	- the total number of cells to be removed
	self.board			- a 2D list of ints to represent the board
	self.box_length		- the square root of row_length

	Parameters:
    row_length is the number of rows/columns of the board (always 9 for this project)
    removed_cells is an integer value - the number of cells to be removed

	Return:
	None
    '''

    # done by Sara !

    def __init__(self, row_length, removed_cells):
        self.row_length = row_length
        self.removed_cells = removed_cells
<<<<<<< Updated upstream
        self.board = [[0 for col in range(row_length)] for row in range(row_length)]
=======
        self.board = [[0] * row_length for _ in range(row_length)]
>>>>>>> Stashed changes
        self.box_length = int(math.sqrt(row_length))
    '''
	Returns a 2D python list of numbers which represents the board

	Parameters: None
	Return: list[list]
    '''
    #done by Sara!
    def get_board(self):
        return self.board

    '''
	Displays the board to the console
    This is not strictly required, but it may be useful for debugging purposes

	Parameters: None
	Return: None
    '''

    # done by Sara!
    def print_board(self):
        for i in range(9):
            print(self.board[i])

    '''
	Determines if num is contained in the specified row (horizontal) of the board
    If num is already in the specified row, return False. Otherwise, return True

	Parameters:
	row is the index of the row we are checking
	num is the value we are looking for in the row

	Return: boolean
    '''

    # Done by Taliya!
    def valid_in_row(self, row, num):
        if num in self.board[row]:  # parses through the specific row
            return False
        return True

    '''
	Determines if num is contained in the specified column (vertical) of the board
    If num is already in the specified col, return False. Otherwise, return True

	Parameters:
	col is the index of the column we are checking
	num is the value we are looking for in the column

	Return: boolean
    '''

    # Done by Taliya!
    def valid_in_col(self, col, num):
        for row in range(self.row_length):
            if num == self.board[row][col]:  # checks the specific col in every row
                return False
        return True

    '''
	Determines if num is contained in the 3x3 box specified on the board
    If num is in the specified box starting at (row_start, col_start), return False.
    Otherwise, return True

	Parameters:
	row_start and col_start are the starting indices of the box to check
	i.e. the box is from (row_start, col_start) to (row_start+2, col_start+2)
	num is the value we are looking for in the box

	Return: boolean
    '''

    # Done by Taliya!
    def valid_in_box(self, row_start, col_start, num):
        for row in range(row_start, row_start + 3):  # parses through row_start to 2 rows after
            for box in range(col_start, col_start + 3):  # goes through every box within the col parameter
                if num == self.board[row][box]:
                    return False
        return True

    '''
    Determines if it is valid to enter num at (row, col) in the board
    This is done by checking that num is unused in the appropriate, row, column, and box

	Parameters:
	row and col are the row index and col index of the cell to check in the board
	num is the value to test if it is safe to enter in this cell

	Return: boolean
    '''

    # Done by Taliya!
    def is_valid(self, row, col, num):
        row_start = (row // self.box_length) * self.box_length  # int division to see which box it's in
        col_start = (col // self.box_length) * self.box_length
        return self.valid_in_row(row, num) and self.valid_in_col(col, num) and self.valid_in_box(row_start, col_start,
                                                                                                 num)

    '''
    Fills the specified 3x3 box with values
    For each position, generates a random digit which has not yet been used in the box

	Parameters:
	row_start and col_start are the starting indices of the box to check
	i.e. the box is from (row_start, col_start) to (row_start+2, col_start+2)

	Return: None
    '''

    def fill_box(self, row_start, col_start):
        #done by Addy
        nums = list(range(1, self.row_length + 1))
        random.shuffle(nums)
        index = 0
        for r in range(3):  # loops through 3 rows
            for c in range(3):  # loops through 3 columns
                self.board[row_start + r][col_start + c] = nums[index]  # places the next number into the correct spot
                index += 1  # moves onto the next

    '''
    Fills the three boxes along the main diagonal of the board
    These are the boxes which start at (0,0), (3,3), and (6,6)

	Parameters: None
	Return: None
    '''

    def fill_diagonal(self):
        #done by Addy
        for i in range(0, self.row_length, self.box_length):
            self.fill_box(i, i)

    '''
    DO NOT CHANGE
    Provided for students
    Fills the remaining cells of the board
    Should be called after the diagonal boxes have been filled

	Parameters:
	row, col specify the coordinates of the first empty (0) cell

	Return:
	boolean (whether or not we could solve the board)
    '''

    def fill_remaining(self, row, col):
        if (col >= self.row_length and row < self.row_length - 1):
            row += 1
            col = 0
        if row >= self.row_length and col >= self.row_length:
            return True
        if row < self.box_length:
            if col < self.box_length:
                col = self.box_length
        elif row < self.row_length - self.box_length:
            if col == int(row // self.box_length * self.box_length):
                col += self.box_length
        else:
            if col == self.row_length - self.box_length:
                row += 1
                col = 0
                if row >= self.row_length:
                    return True

        for num in range(1, self.row_length + 1):
            if self.is_valid(row, col, num):
                self.board[row][col] = num
                if self.fill_remaining(row, col + 1):
                    return True
                self.board[row][col] = 0
        return False

    '''
    DO NOT CHANGE
    Provided for students
    Constructs a solution by calling fill_diagonal and fill_remaining

	Parameters: None
	Return: None
    '''

    def fill_values(self):
        self.fill_diagonal()
        self.fill_remaining(0, self.box_length)

    '''
    Removes the appropriate number of cells from the board
    This is done by setting some values to 0
    Should be called after the entire solution has been constructed
    i.e. after fill_values has been called

    NOTE: Be careful not to 'remove' the same cell multiple times
    i.e. if a cell is already 0, it cannot be removed again

	Parameters: None
	Return: None
    '''

    # done by Sara !
    def remove_cells(self):
        count = self.removed_cells
        while count > 0:
<<<<<<< Updated upstream
           row = random.randint(0, self.row_length - 1)
           col = random.randint(0, self.row_length - 1)
           if self.board[row][col] != 0:
               self.board[row][col] = 0
               count -= 1
=======
            row = random.randint(0, self.row_length - 1)
            col = random.randint(0, self.row_length - 1)
            if self.board[row][col] != 0:
                self.board[row][col] = 0
                count -= 1
>>>>>>> Stashed changes


'''
DO NOT CHANGE
Provided for students
Given a number of rows and number of cells to remove, this function:
1. creates a SudokuGenerator
2. fills its values and saves this as the solved state
3. removes the appropriate number of cells
4. returns the representative 2D Python Lists of the board and solution

Parameters:
size is the number of rows/columns of the board (9 for this project)
removed is the number of cells to clear (set to 0)

Return: list[list] (a 2D Python list to represent the board)
'''


def generate_sudoku(size, removed):
    sudoku = SudokuGenerator(size, removed)
    sudoku.fill_values()
    board = sudoku.get_board()
    sudoku.remove_cells()
    board = sudoku.get_board()
    return board


class Cell:
    def __init__(self, value, row, col, screen):
        # done by natalie!
        self.value = value
        self.temp = 0
        self.row = row
        self.col = col
        self.screen = screen
        self.selected = False
        self.is_fixed = value != 0

    # Constructor for the Cell class
    def set_cell_value(self, value):
        # done by natalie!
        self.value = value
        self.temp = 0

    # Setter for this cell’s value
    def set_sketched_value(self, value):
        # done by natalie!
        self.temp = value

    # Setter for this cell’s sketched value
    def draw(self):
        # done by natalie!
        num_font = pygame.font.SysFont('Comic Sans MS', 40)
        x = self.col * SQUARE_SIZE
        y = self.row * SQUARE_SIZE
        color = (255, 192, 203)
        if self.selected:
            if self.value == 0:
                color = (255, 172, 183)
            else:
                color = (255, 105, 180)
        pygame.draw.rect(self.screen, color, (x, y, SQUARE_SIZE, SQUARE_SIZE))
        if self.temp != 0 and self.value == 0:
            text = num_font.render(str(self.temp), True, (128, 128, 128))
            self.screen.blit(text, (x + 5, y + 5))
        elif self.value != 0:
            text = num_font.render(str(self.value), True, (0, 0, 0))
            self.screen.blit(text,
                             (x + (SQUARE_SIZE - text.get_width()) / 2, y + (SQUARE_SIZE - text.get_height()) / 2))

    """ Draws this cell, along with the value inside it. If this cell has a nonzero value,
     that value is displayed.Otherwise, no value is displayed in the cell.The cell is outlined red if it is currently selected."""


class Board:
    # This class represents an entire Sudoku board. A Board object has 81 Cell objects.
    # done by Sara !
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.rows = BOARD_SIZE
        self.cols = BOARD_SIZE
        self.generator = generate_sudoku(BOARD_SIZE, difficulty)
        self.position = (0, 0)
        self.cells = [[Cell(self.generator[r][c], r, c, screen) for c in range(BOARD_SIZE)] for r in range(BOARD_SIZE)]


    # Constructor for the Board class.screen is a window from PyGame.difficulty is a variable to indicate if the user chose easy medium, or hard.
    def draw(self):
<<<<<<< Updated upstream
       for row in self.cells:
           for cell in row:
               cell.draw()
       for i in range(self.rows + 1):
           width = 3 if i % 3 == 0 else 1
           pygame.draw.line(self.screen, (0, 0, 0), (i * SQUARE_SIZE, 0), (i * SQUARE_SIZE, BOARD_SIZE * SQUARE_SIZE), width)
           pygame.draw.line(self.screen, (0, 0, 0), (0, i * SQUARE_SIZE), (BOARD_SIZE * SQUARE_SIZE, i * SQUARE_SIZE), width)
=======
        for row in self.cells:
            for cell in row:
                cell.draw()
        for i in range(self.rows + 1):
            width = 3 if i % 3 == 0 else 1
            pygame.draw.line(self.screen, (0, 0, 0), (i * SQUARE_SIZE, 0), (i * SQUARE_SIZE, BOARD_SIZE * SQUARE_SIZE),
                             width)
            pygame.draw.line(self.screen, (0, 0, 0), (0, i * SQUARE_SIZE), (BOARD_SIZE * SQUARE_SIZE, i * SQUARE_SIZE),
                             width)
>>>>>>> Stashed changes
        # Draws an outline of the Sudoku grid, with bold lines to delineate the 3x3 boxes .Draws every cell on this board.

    # Done by Taliya!
    def select(self, row, col):
        # Marks the cell at (row, col) in the board as the current selected cell. Once a cell has been selected, the user can edit its value or sketched value.
        self.cells[self.position[0]][self.position[1]].selected = False  # changes the old selected cell
        self.position = (row, col)  # sets the new position
        self.cells[row][col].selected = True

    # Done by Taliya!
    def click(self, x, y):
        # If a tuple of (x,y) coordinates is within the displayed board,this function returns a tuple of the (row, col) of the cell which was clicked. Otherwise, this function returns None.
        row = min(max(y // SQUARE_SIZE, 0), BOARD_SIZE - 1)  # Checks if the click happened within the board
        col = min(max(x // SQUARE_SIZE, 0), BOARD_SIZE - 1)
        return row, col

    # Done by Taliya!
    def clear(self):
        # Clears the value cell. Note that the user can only remove the cell values and sketched values that are filled by themselves.
        row, col = self.position
        if self.cells[row][col].value == 0:
            self.cells[row][col].temp = 0

    def sketch(self, value):
        # done by Sara !
        row, col = self.position
        if self.cells[row][col].value == 0:
<<<<<<< Updated upstream
           self.cells[row][col].temp = value
=======
            self.cells[row][col].temp = value
>>>>>>> Stashed changes
        # Sets the sketched value of the current selected cell equal to the user entered value. It will be displayed at the top left corner of the cell using the draw() function.

    def place_number(self, value):
        #done by Addy
        row, col = self.position
        cell = self.cells[row][col]
        if cell.value == 0:
            cell.set_cell_value(cell.temp)
         # Sets the value of the current selected cell equal to the user entered value. Called when the user presses the Enter key.
    
    def reset_to_original(self):
        #done by Addy
        for row in range(Board):
            for col in range(Board):
                original = self.generator[row][col]
                self.cells[row][col].value = self.generator[row][col]
                self.cells[row][col].temp = 0
        # Resets all cells in the board to their original values(0 if cleared, otherwise the corresponding digit).

    def is_full(self):
        #done by Addy
        for row in range(9):
            for col in range(9):
                if self.cells[row][col].value == 0:
                    return False
        return True
    # Returns a Boolean value indicating whether the board is full or not.

    def update_board(self):
        # done by natalie!
        self.board = [[cell.value for cell in row] for row in self.cells]

    def find_empty(self):
        # done by natalie!
        self.update_board()
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                if self.board[r][c] == 0:
                    return r, c
        return None

    def check_board(self):
        # done by natalie!
        self.update_board()
        for i in range(BOARD_SIZE):
            nums_row = [0] * (BOARD_SIZE + 1)
            nums_col = [0] * (BOARD_SIZE + 1)
            for j in range(BOARD_SIZE):
                n_row = self.board[i][j]
                n_col = self.board[j][i]
                if nums_row[n_row] or nums_col[n_col]:
                    return False
                nums_row[n_row] = nums_col[n_col] = 1

        for box_row in range(0, BOARD_SIZE, 3):
            for box_col in range(0, BOARD_SIZE, 3):
                nums_box = [0] * (BOARD_SIZE + 1)
                for r in range(box_row, box_row + 3):
                    for c in range(box_col, box_col + 3):
                        n = self.board[r][c]
                        if nums_box[n]:
                            return False
                        nums_box[n] = 1
        return True


