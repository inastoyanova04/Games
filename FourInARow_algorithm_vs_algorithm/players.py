# -*- coding: utf-8 -*-
"""
Created on Sat Sep 28 12:49:46 2024

@author: Ina
"""

from __future__ import annotations
from abc import abstractmethod
import numpy as np
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from heuristics import Heuristic
    from board import Board


class PlayerController:
    """Abstract class defining a player
    """
    def __init__(self, player_id: int, game_n: int, heuristic: Heuristic) -> None:
        """
        Args:
            player_id (int): id of a player, can take values 1 or 2 (0 = empty)
            game_n (int): n in a row required to win
            heuristic (Heuristic): heuristic used by the player
        """
        self.player_id = player_id
        self.game_n = game_n
        self.heuristic = heuristic


    def get_eval_count(self) -> int:
        """
        Returns:
            int: The amount of times the heuristic was used to evaluate a board state
        """
        return self.heuristic.eval_count
    

    def __str__(self) -> str:
        """
        Returns:
            str: representation for representing the player on the board
        """
        if self.player_id == 1:
            return 'X'
        return 'O'
        

    @abstractmethod
    def make_move(self, board: Board) -> int:
        """Gets the column for the player to play in

        Args:
            board (Board): the current board

        Returns:
            int: column to play in
        """
        pass


class MinMaxPlayer(PlayerController):
    """Class for the minmax player using the minmax algorithm
    Inherits from Playercontroller
    """
    def __init__(self, player_id: int, game_n: int, depth: int, heuristic: Heuristic) -> None:
        """
        Args:
            player_id (int): id of a player, can take values 1 or 2 (0 = empty)
            game_n (int): n in a row required to win
            depth (int): the max search depth
            heuristic (Heuristic): heuristic used by the player
        """
        super().__init__(player_id, game_n, heuristic)
        self.depth = depth

    def make_move(self, board: Board) -> int:
        """Gets the column for the player to play in

        Args:
            board (Board): the current board

        Returns:
            int: column to play in
        """
        # Initiate MinMax search with a recursive helper function
        _, move = self.minmax(board, self.depth, True)
        return move

    def minmax(self, board: Board, depth: int, maximiser: bool) -> (float, int):
        """Gets the best column for the player to play in and the evaluation of the correspoding board,
            usinng the Minimax algorithm without pruning

        Args:
            board (Board): the current board
            depth (int): the maximum depth of recursion/tree
            maximiser (bool): True if it is the maximiser's turn and False if it is the minimiser's turn

        Returns:
            float, int: the best value and the best move
        """

        value : float
        move = -1 # invalid move that will be returned if the board is full. It prevents from returning unmeaningful result
        
        # Base case
        if depth == 0 or self.heuristic.winning(board.get_board_state(), self.game_n) != 0: # checks whether the maximum is reached or there is a winner
            return self.heuristic.evaluate_board(self.player_id, board), move
        
        # Recursive case
        # Maximiser's turn
        elif maximiser:
            value = np.NINF
            for col in range(board.width):
                if board.is_valid(col): # checks whether it can be played in the column
                    new_board = board.get_new_board(col, self.player_id) # initialiazing a new board after playing in the column
                    new_value, _ = self.minmax(new_board, depth-1, not maximiser) # TREE structure. The new value is found by recursion
                    
                    # update the value and the best move if new_value is larger
                    if new_value > value:
                        value = new_value
                        move = col
        
        # Minimiser's turn
        else:
            value = np.inf
            for col in range(board.width):
                if board.is_valid(col): # checks whether it can be played in the column
                    new_board = board.get_new_board(col, 3-self.player_id) # initialiazing a new board after the other player played in the column
                    new_value, _ = self.minmax(new_board, depth-1, not maximiser) # TREE structure. The new value is found by recursion
                    # update the value and the best move if new_value is smaller
                    if new_value < value:
                        value = new_value
                        move = col
        return value, move
        
class AlphaBetaPlayer(PlayerController):
    """Class for the minmax player using the minmax algorithm with alpha-beta pruning
    Inherits from Playercontroller
    """
    def __init__(self, player_id: int, game_n: int, depth: int, heuristic: Heuristic) -> None:
        """
        Args:
            player_id (int): id of a player, can take values 1 or 2 (0 = empty)
            game_n (int): n in a row required to win
            depth (int): the max search depth
            heuristic (Heuristic): heuristic used by the player
        """
        super().__init__(player_id, game_n, heuristic)
        self.depth = depth

    def make_move(self, board: Board) -> int:
        """Gets the column for the player to play in

        Args:
            board (Board): the current board

        Returns:
            int: column to play in
        """
        # Start Alpha-Beta search with the initial alpha-beta values
        _, move = self.alpha_beta(board, self.depth, np.NINF, np.inf, True)
        return move

    def alpha_beta(self, board: Board, depth: int, alpha: float, beta: float, maximiser: bool) -> (float, int):
        """Gets the best column for the player to play in and the evaluation of the correspoding board,
            using the Minimax algorithm with Alpha-Beta pruning

        Args:
            board (Board): the current board
            depth (int): the maximum depth of recursion/tree
            alpha (float): the current alpha value
            beta (float): the current beta value
            maximiser (bool): True if it is the maximiser's turn and False if it is the minimiser's turn

        Returns:
            float, int: the best value and the best move
        """
        value: float
        move = -1  # invalid move that will be returned if the board is full. It prevents from returning unmeaningful result
    
        # Base case
        if depth == 0 or self.heuristic.winning(board.get_board_state(), self.game_n) != 0: # checks whether the maximum is reached or there is a winner
            return self.heuristic.evaluate_board(self.player_id, board), move
    
        # Recursive case
        # Maximiser's turn
        if maximiser:
            value = np.NINF
            for col in range(board.width):
                if board.is_valid(col): # checks whether it can be played in the column
                    new_board = board.get_new_board(col, self.player_id) # initialiazing a new board after playing in the column
                    new_value, _ = self.alpha_beta(new_board, depth - 1, alpha, beta, not maximiser) # TREE structure. The new value is found by recursion
                    alpha = max(alpha, new_value)
                    # update the value and the best move if new_value is larger
                    if new_value > value:
                        value = new_value
                        move = col
                    # update alpha if the value is larger
                    # break if alpha is bigger or equal to alpha
                    if alpha >= beta:
                        return value, move
        
        # Minimiser's turn
        else:
            value = np.inf
            for col in range(board.width):
                if board.is_valid(col): # checks whether it can be played in the column
                    new_board = board.get_new_board(col, 3 - self.player_id) # initialiazing a new board after the other player played in the column
                    new_value, _ = self.alpha_beta(new_board, depth - 1, alpha, beta, not maximiser) # TREE structure. The new value is found by recursion
                    # update beta if the value is smaller
                    beta = min(beta, new_value)
                    # update the value and the best move if new_value is smaller
                    if new_value < value:
                        value = new_value
                        move = col

                    # break if alpha is bigger or equal to alpha
                    if alpha >= beta:
                        return value, move
    
        return value, move

class HumanPlayer(PlayerController):
    """Class for the human player
    Inherits from Playercontroller
    """
    def __init__(self, player_id: int, game_n: int, heuristic: Heuristic) -> None:
        """
        Args:
            player_id (int): id of a player, can take values 1 or 2 (0 = empty)
            game_n (int): n in a row required to win
            heuristic (Heuristic): heuristic used by the player
        """
        super().__init__(player_id, game_n, heuristic)

    
    def make_move(self, board: Board) -> int:
        """Gets the column for the player to play in

        Args:
            board (Board): the current board

        Returns:
            int: column to play in
        """
        print(board)

        if self.heuristic is not None:
            print(f'Heuristic {self.heuristic} calculated the best move is:', end=' ')
            print(self.heuristic.get_best_action(self.player_id, board) + 1, end='\n\n')

        col: int = self.ask_input(board)

        print(f'Selected column: {col}')
        return col - 1
    

    def ask_input(self, board: Board) -> int:
        """Gets the input from the user

        Args:
            board (Board): the current board

        Returns:
            int: column to play in
        """
        try:
            col: int = int(input(f'Player {self}\nWhich column would you like to play in?\n'))
            assert 0 < col <= board.width
            assert board.is_valid(col - 1)
            return col
        except ValueError: # If the input can't be converted to an integer
            print('Please enter a number that corresponds to a column.', end='\n\n')
            return self.ask_input(board)
        except AssertionError: # If the input matches a full or non-existing column
            print('Please enter a valid column.\nThis column is either full or doesn\'t exist!', end='\n\n')
            return self.ask_input(board)

