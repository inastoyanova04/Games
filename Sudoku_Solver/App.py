""" 
Assignment 2 : sodoku solver
group 25
22/11/2024
Ina Stoyanova s1124028
Ida Sterk s1124414
"""

import os
from Game import Game
from Sudoku import Sudoku

sudoku_folder = os.path.join(os.path.dirname(__file__), "Sudokus")

class App:
    @staticmethod
    def solve_sudoku(sudoku_file, heuristic):
        """
        Interprets the results after trying to solve the sudoku
        @param: sudoku and heuristic
        """
        game = Game(Sudoku(sudoku_file)) # Initialize the game
        game.show_sudoku() # print the board of the sudoku
        
        solved, evaluation = game.solve(heuristic) # solve the sudoku given the specified heuristic
        if solved and game.valid_solution():
            # Show the solved sudoku and the number of evaluations
            game.show_sudoku()
            print("Solved!")
            print('Number of evaluations:', evaluation)
        else:
            # Show the sudoku's board and the number of evaluations after reaalizing that it is not solvable
            game.show_sudoku()
            print("Could not solve this sudoku :(")
            print('Number of evaluations:', evaluation)


    @staticmethod
    def start():
        """
        Handles the interaction with the user
        """
        while True:
            file_num = input("Enter Sudoku file (1-5): ")
            print("\n")
            heuristic = input("Which heuristic do you want to use?\n1 - minimum remaining values\n2 - arc to a finalized field\n3 - no heuristic\n")
            print("\n")
            

            file = None
            for filename in os.listdir(sudoku_folder): # Checks if the chosen sudoku exists
                if file_num in filename:
                    file = filename
            if file is not None:
                App.solve_sudoku(os.path.join(sudoku_folder, file), heuristic)
            else:
                print("Invalid choice")

            continue_input = input("Continue? (yes/no): ")
            if continue_input.lower() != 'yes':
                break


if __name__ == "__main__":
    App.start()

