import math, random, pygame

"""
This was adapted from a GeeksforGeeks article "Program for Sudoku Generator" by Aarti_Rathi and Ankur Trisal
https://www.geeksforgeeks.org/program-sudoku-generator/

"""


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
        self.board = [[0 for col in range(row_length)] for row in range(row_length)]
        self.box_length = row_length ** .5
    '''
	Returns a 2D python list of numbers which represents the board

	Parameters: None
	Return: list[list]
    '''

    def get_board(self):
       return self.board

    '''
	Displays the board to the console
    This is not strictly required, but it may be useful for debugging purposes

	Parameters: None
	Return: None
    '''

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
    #Done by Taliya!
    def valid_in_row(self, row, num):
        if num in self.board[row]: #parses through the specific row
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
        for row in self.board:
            if num == self.board[row][col]: #checks the specific col in every row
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
        for row in self.board[row_start:row_start + 3]: #parses through row_start to 2 rows after
            for box in row[col_start:col_start + 3]: #goes through every box within the col parameter
                if num == box:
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
        row_valid = self.valid_in_row(row, num)
        col_valid = self.valid_in_col(col, num)
        row_start = row - (row % 3) #uses mod to see how for the given row is from row_start
        col_start = col - (col % 3) #same method for finding col_start
        box_valid = self.valid_in_box(row_start, col_start, num)
        if row_valid and col_valid and box_valid: #if all return True, then it's valid
            return True
        else:
            return False

    '''
    Fills the specified 3x3 box with values
    For each position, generates a random digit which has not yet been used in the box

	Parameters:
	row_start and col_start are the starting indices of the box to check
	i.e. the box is from (row_start, col_start) to (row_start+2, col_start+2)

	Return: None
    '''

    def fill_box(self, row_start, col_start):
        nums = list(range(1, self.row_length + 1))
        random.shuffle(nums)
        index = 0
        for r in range(3): #loops through 3 rows
            for c in range(3): #loops through 3 columns
                self.board[row_start + r][col_start + c] = nums[index] #places the next number into the correct spot
                index += 1 #moves onto the next

    '''
    Fills the three boxes along the main diagonal of the board
    These are the boxes which start at (0,0), (3,3), and (6,6)

	Parameters: None
	Return: None
    '''

    def fill_diagonal(self):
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
        removed = 0
        while removed < self.removed_cells:
            row = random.randint(0, self.row_length -1)
            col = random.randint(0, self.row_length -1)
            if self.board[row][col] != 0:
                self.board[row][col] = 0
            removed += 1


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
        #done by natalie!
        self.value = value
        self.sketched_value = 0
        self.row = row
        self.col = col
        self.screen = screen
        self.selected = False
        

    # Constructor for the Cell class
    def set_cell_value(self, value):
        #done by natalie!
        self.value = value
        # once we commit the value, clear any sketch
        self.sketched_value = 0

    # Setter for this cell’s value
    def set_sketched_value(self, value):
        #done by natalie!
        self.sketched_value = value

    # Setter for this cell’s sketched value
    def draw(self):
        #done by natalie!
        width = self.screen.get_width()
        height = self.screen.get_height()
        cell_size = min(width, height) // 9

        x = self.col * cell_size
        y = self.row * cell_size
        rect = pygame.Rect(x, y, cell_size, cell_size)

        # fill background
        pygame.draw.rect(self.screen, (255, 255, 255), rect)

        pygame.font.init()

        # draw confirmed value
        if self.value != 0:
            font = pygame.font.SysFont(None, int(cell_size * 0.7))
            text = font.render(str(self.value), True, (0, 0, 0))
            text_rect = text.get_rect(center=rect.center)
            self.screen.blit(text, text_rect)
            
        elif self.sketched_value != 0:
            font = pygame.font.SysFont(None, int(cell_size * 0.5))
            text = font.render(str(self.sketched_value), True, (128, 128, 128))
            text_rect = text.get_rect()
            text_rect.topleft = (x + 5, y + 5)
            self.screen.blit(text, text_rect)

        # outline (red if selected, black otherwise)
        border_color = (255, 0, 0) if self.selected else (0, 0, 0)
        pygame.draw.rect(self.screen, border_color, rect, 2)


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
        self.rows = 9
        self.cols = 9
        self.model = None
        self.generator = generate_sudoku(9, difficulty)
        self.position = (0,0)
        self.cells = [[None] * 9 for cell in range(9)]

        for row in range(9):
            for col in range(9):
                self.cells[row][col] = Cell(self.generator[row][col], row, col, screen)


    # Constructor for the Board class.screen is a window from PyGame.difficulty is a variable to indicate if the user chose easy medium, or hard.
    def draw(self):
        for row in range(self.rows):
            for col in range(self.cols):
                self.cells[col][row].draw()
            cell_size = 50
        for line in range(self.rows + 1):
            line_width = 1
            if line % 3 == 0:
                line_width = 3
            pygame.draw.line(self.screen, (0,0,0), (line * cell_size, 0), (line * cell_size, cell_size * self.cols), line_width)

        for line in range (self.cols + 1):
            line_width = 1
            if line % 3 == 0:
                line_width = 3
            pygame.draw.line(self.screen, (0,0,0), (0, line * cell_size), (cell_size * self.rows, line * cell_size), line_width)
        # Draws an outline of the Sudoku grid, with bold lines to delineate the 3x3 boxes .Draws every cell on this board.

    # Done by Taliya!
    def select(self, row, col):
        # Marks the cell at (row, col) in the board as the current selected cell. Once a cell has been selected, the user can edit its value or sketched value.
        old_row, old_col = self.position
        self.cells[old_row][old_col].selected = False
        self.cells[row][col].selected = True #goes to the Cell class to change the selected status

    # Done by Taliya!
    def click(self, x, y):
        # If a tuple of (x,y) coordinates is within the displayed board,this function returns a tuple of the (row, col) of the cell which was clicked. Otherwise, this function returns None.
        if (0 < self.x < 255) and (0 < self.y < 255):
            row = self.x // 9 #9 rows and columns; will add a row or col at the grid line
            col = self.y // 9
            coordinate = (row, col)
            self.position = coordinate #updates the internal board location tracker???
            return coordinate
        return None

    # Done by Taliya!
    def clear(self):
        # Clears the value cell. Note that the user can only remove the cell values and sketched values that are filled by themselves.
        row, col = self.position
        if self.cells[row][col].sketched_value != 0: #not sure how to check if the set value was og or not
            self.cells[row][col].sketched_value = 0
            self.cells[row][col].value = 0


    def sketch(self, value):
        # done by Sara !
        row = self.position[0]
        col = self.position[1]
        if self.cells[row][col].value == 0:
            self.cells[row][col].set_sketched_value(value)
        # Sets the sketched value of the current selected cell equal to the user entered value. It will be displayed at the top left corner of the cell using the draw() function.

    def place_number(self, value):
        pass
        # Sets the value of the current selected cell equal to the user entered value. Called when the user presses the Enter key.

    def reset_to_original(self):
        pass
        # Resets all cells in the board to their original values(0 if cleared, otherwise the corresponding digit).

    def is_full(self):
        pass
        # Returns a Boolean value indicating whether the board is full or not.

    def update_board(self):
        #done by natalie!
         for height in range(9):
            for width in range(9):
                self.board[height][width] = self.cells[height][width].value
        # updates the underlying 2d board with the values in all cells.

    def find_empty(self):
        #done by natalie!
         # make sure board is in sync with the Cell objects
        self.update_board()

        for height in range(9):
            for width in range(9):
                if self.board[height][width] == 0:
                    return (height, width)
        return None
        # Finds an empty cell and returns its row and col as a tuple (x,y)

    def check_board(self):
        #done by natalie!
        self.update_board()

        # no zeros allowed in a completed board
        for row in self.board:
            if 0 in row:
                return False

        
