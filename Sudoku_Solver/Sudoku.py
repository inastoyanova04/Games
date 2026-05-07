from Field import Field

class Sudoku:

    def __init__(self, filename):
        self.board = self.read_sudoku(filename) # self.board = grid

    def __str__(self):
        output = "╔═══════╦═══════╦═══════╗\n"
        # iterate through rows
        for i in range(9):
            if i == 3 or i == 6:
                output += "╠═══════╬═══════╬═══════╣\n"
            output += "║ "
            # iterate through columns
            for j in range(9):
                if j == 3 or j == 6:
                    output += "║ "
                output += str(self.board[i][j]) + " "
            output += "║\n"
        output += "╚═══════╩═══════╩═══════╝\n"
        return output

    @staticmethod
    def read_sudoku(filename):
        """
        Read in a sudoku file
        @param filename: Sudoku filename
        @return: A 9x9 grid of Fields where each field is initialized with all its neighbor fields
        """
        assert filename is not None and filename != "", "Invalid filename"
        # Setup 9x9 grid
        grid = [[Field for _ in range(9)] for _ in range(9)] #list of size 9x9, every item is a field object

        try:
            with open(filename, "r") as file:
                for row, line in enumerate(file):
                    for col_index, char in enumerate(line):
                        if char == '\n':
                            continue
                        if int(char) == 0:
                            grid[row][col_index] = Field()
                        else:
                            grid[row][col_index] = Field(int(char))

        except FileNotFoundError:
            print("Error opening file: " + filename)

        Sudoku.add_neighbours(grid)
        return grid

    @staticmethod
    def add_neighbours(grid): 
        """
        Adds a list of neighbors to each field
        @param grid: 9x9 list of Fields
        """

        for r in range(9):
            for c in range(9): #field grid[r][c]
                for i in range(9): 
                    for j in range(9): #loop over all other fields to add neighbours for field grid[r][c]
                        if (i == r or j == c or (r // 3 == i // 3 and c // 3 == j // 3)): #row, column, block
                            if grid[r][c] != grid[i][j]: #don't add the field to its own neighbourlist
                                grid[r][c].neighbours.append((grid[r][c],grid[i][j]))


    def board_to_string(self):
        output = ""
        for row in range(len(self.board)):
            for col in range(len(self.board[row])):
                output += self.board[row][col].get_value()
            output += "\n"
        return output

    def get_board(self):
        return self.board
