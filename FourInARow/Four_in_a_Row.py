"""
Artificial Intelligence Lab Skills
Assignment 3

Author(s): Ina Stoyanova (s1124028) and Ida Sterk (s1124414)
Group: 33
Contributor(s): 
Average hours spent per person: 12 (no, this is not exaggerated)
"""
import random

class Player(object):
    def __init__(self, symbol):
        """
        Returns Player - object

        Args:
        self(Player): the object
        symbol(str): the symbol with which the player will play the game

        Returns:
        self(Player): the player
        """
        self.symbol = symbol
        self.set_name()
        
    def set_name(self):
        """
        This function will be deffined in the next classes.
        """
        pass

    def get_name(self):
        """
        Returns the name of the player
        
        Args:
        self(Player): the object 
            
        Returns:
            self.name(str): the name of the player
        """
        return self.name
    
    
    def __str__(self):
        """
        Returns the symbol of the player
        
        Args:
        self(Player): the object 
            
        Returns:
            self.symbol(str): the symbol of the player
        """
        return self.symbol
        

    def __eq__(self, other):
       """
        Returns True if the players are equal and False otherwise
        
        Args:
        self(Player): the object
        other(Player): the object
            
        Returns:
            True if self == other and False otherwise
        """
       if isinstance(self, HumanPlayer): # self is a human

           if isinstance(other, RandomComputerPlayer): # other is a computer
               return False
           elif other == None: # other is None
               return False
           else: # other is a human and the program checks if the symbols are the same
               if self.symbol == other.symbol: 
                   return True
               else:
                   return False
       
       elif isinstance(self, RandomComputerPlayer): # self is a computer
           if isinstance(other, HumanPlayer): # other is a human
               return False
           elif other == None: # other is None
               return False
           else: # other is a computer and then it checks whether the symbols are the same
               if self.symbol == other.symbol:
                   return True
               else:
                   return False
       elif self == None and other == None: # if self and other are both None, it returns true
           return True
       else: #self is None and other is either a human or a computer
           return False
      
    
class HumanPlayer(Player):   
    def set_name(self):
        """
        Returns a Player object with a specific name
        
        Args:
        self(Player): the object
            
        Returns:
            self(Player)
        """
        self.name = input("Player " + self.symbol + ", what is your name?\n")
        return self
    
    def play(self):
        """
        Returns the column where the player wants to play
        
        Args:
        self(Player): the object
            
        Returns:
            column(int): the integer, provided by the user
            ValueError: if the input given by the user is not an integer
        """
        column = input("Which column do you want to play? ")
        try:
            column = int(column)
            return column
        except:
            return ValueError

    
class RandomComputerPlayer(Player):
    def set_name(self):
        """
        Returns a Player object with a specific name
        
        Args:
        self(Player): the object
            
        Returns:
            self(Player)
        """
        self.name = "RandomAI"
        return self 
    
    def play(self):
        """
        Returns the column where the player will put its symbol
        
        Args:
        self(Player): the object
            
        Returns:
            column(int): a random number between 0 and 6
        """
        column = random.randrange(7)
        return column
    
class Board():
    #constructor
     def __init__(self, width=7, height=6): 
        """
        Returns a Board object with predefault width = 7 and height = 6
        
        Args:
        self(Board): the object
            
        Returns:
            self(Board): an empty board
        """
        board = self.reset_board()
        self.board = board
     
     def reset_board(self):
        """
        Returns a Board object which consists of only Nones
        
        Args:
        self(Board): the object
            
        Returns:
            self(Board): empty board
        """
        board = []
        for i in range(7): # creats 7 columns
            # the column is a list of 6 Nones
            column = [None, None, None, None, None, None]
            board.append(column)
        return board


     def __str__(self):
          """
        Returns a string coresponding to the way in which the board should be printed
        
        Args:
        self(Board): the object
            
        Returns:
            boardP(str): a string corresponding to the way it should be printed
        """
          boardP = "0 1 2 3 4 5 6\n" # initial row that gives information about the columns' number
          for i in range(5,-1,-1): # the loop iterates over the elements in each list and counts from 5 to 0
              for j in range(7): # the loop iterates over the columns and couts from 0 to 6
                  if self.board[j][i] == None: # slopes the indeces
                      element = ". "
                  else:
                      player = self.board[j][i]
                      element = player.symbol + " " # adds the symbol of the player to the board
                  boardP += element
              boardP = boardP + "\n"
    
          return boardP

     def get_column_height(self, column):
        """
        Returns the height of the given column
        
        Args:
        self(Board): the object
        column(int): the column in which the player just played
            
        Returns:
            heigth(int): the number of places filled in the given column
        """
        height = 0
        for i in range(len(self.board[column])): # loops over the items in the given column
            if self.board[column][i]!= None:
                height+= 1
        return height 
     
     def play(self, column, player):
         """
        Returns a Board object. The player is put on the first possible place in the given column
        
        Args:
        self(Board): the object
        column(int): the column wher the player wants to play
        player(Player): the given player
            
        Returns:
            None if the column was valid
            Assertion Error if the column is not within range or already full
        """
         if column <=6 and column >= 0:
            height = self.get_column_height(column)
            if height <6:
                self.board[column][height] = player
                return None
            else:
                return AssertionError
         else:
            return AssertionError
         
     def is_full(self):
        """
        Returns True if the board is full and False otherwise.
        
        Args:
        self(Board): the object
            
        Returns:
            full(boolean) - True if the the players cannnot play anywhere on the board
        """
        full = True
        for list in self.board:
            for element in list:
                if element == None:
                    full = False
                    return full
                else:
                    continue
        return full
     
     def is_winner(self, column, player):
         """
        Returns True if the given player winns the game with his/her last move.
        
        Args:
        self(Board): the object
        column(int): the column wher the player wants to play
        player(Player): the given player
            
        Returns:
            True if the player winns the game (if he/she put four of his/her symbols next to each other - horizontally/vertically/diagonally)
        """
         count = 0
         height = self.get_column_height(column) - 1 # the height is the row where the last move was made
         currentLocation = self.board[column][height]
         if currentLocation != None:
            # horizontal 
            for i in range(7):
                if self.board[i][height] != currentLocation:
                    count = 0
                    continue
                else:
                    count += 1
                    if count >= 4:
                        return True
                    
            
            # vertical
            for i in range(6):
                if self.board[column][i] != currentLocation:
                    count = 0
                    continue
                else:
                    count += 1
                    if count >= 4:
                        return True

            
                    
            # diagonal - bottomleft to topright
            diagonal = [] # create  list with the coordinates of the diagonal
            for i,j in zip(range(1,6), range(1,6)):# leftside
                try:
                    if column-i < 0 or height - j < 0: 
                        break
                    self.board[column-i][height-j] # testing whether we are still on the board
                    diagonal.append((column-i,height-j)) # if so, no error is raised and we can add the coordinates to the list diagonal
                except:
                    pass
            for i,j in zip(range(6), range(6)): # rightside
                try:                  
                    self.board[column+i][height+j] # testing whether we are still on the board
                    diagonal.append((column+i,height+j)) # if so, no error is raised and we can add the coordinates to the list diagonal
                except:
                    pass

            
            sorted_diagonal = sorted(diagonal) # sorts the coordinates in the diagonal list

            for coordinate in sorted_diagonal:
                column_ = coordinate[0]
                height_ = coordinate[1]

                # checks if the symbol in the given coordinates is the same as the one in the current location
                if self.board[column_][height_] != currentLocation: 
                    count = 0
                    continue
                else:
                    count += 1
                    if count >= 4:
                        return True
            
            # upperleft to lowerright corner       
            diagonal = []
            for i,j in zip(range(1,6), range(1,6)): # leftside
                try:
                    if column-i < 0:
                        break
                    self.board[column-i][height+j] # testing whether we are still on the board
                    diagonal.append((column-i,height+j)) # if so, no error is raised and we can add the coordinates to the list diagonal
                except:
                    pass
            for i,j in zip(range(6), range(6)): # rightside
                try:
                    if height - j < 0: 
                        break
                    self.board[column+i][height-j] # testing whether we are still on the board
                    diagonal.append((column+i,height-j)) # if so, no error is raised and we can add the coordinates to the list diagonal
                except:
                    pass

            
            sorted_diagonal = sorted(diagonal)

            for coordinate in sorted_diagonal:
                column_ = coordinate[0]
                height_ = coordinate[1]

                # checks if the symbol in the given coordinates is the same as the one in the current location
                if self.board[column_][height_] != currentLocation:
                    count = 0
                    continue
                else:
                    count += 1
                    if count >= 4:
                        return True
  
            return False  
         else: 
             return False # if current location == None
            
class ConnectFour():
    def __init__(self): # constructor
        board = Board() 
        self.board = board  

    def play(self):
        """
        Returns a message if the board is full; if there is a winner or if the column the player wants to put a piece in in not valid.
        
        Args:
        self(ConnectFour): the object
            
        Returns:
            (str): "Player .... won the game!" - when there is a winner
                   "The board is full" - when there is no way to play more
                   "Invalid column" - when the column is full or the column does not exits
                   "Invalid input" - when the column input is not an integer
        """
        combination_players = input("Do you want to play Human-Human [HH], Human-Computer [HC] or Computer-Computer [CC]? ") # the player chooses the type of the game
        # creates players
        if combination_players == "HH":
            player1 = HumanPlayer('x')
            player2 = HumanPlayer("o")    
        elif combination_players == "HC":
            player1 = HumanPlayer('x')
            player2 = RandomComputerPlayer("o")    
        elif combination_players == "CC":
            player1 = RandomComputerPlayer('x')
            player2 = RandomComputerPlayer("o")    
        else: 
            print("invalid input")
        
        board = self.board
        board.reset_board() # creates an empty board
        print(board)

        player1_str = player1.get_name() + " ('" + str(player1) + "')"
        player2_str = player2.get_name() + " ('" + str(player2) + "')"
    
        i = 1

        while board.is_full() == False:
                try: # handles the case when the column is full
                    if i%2 == 0: # even
                        player = player2
                        player_str = player2_str
                    else:
                        player = player1
                        player_str = player1_str

                    print("---------- \nThis is round " + str(i) + ". " + str(player_str) + " it is your turn!")
                    while True:
                        column = player.play()
                        if column == ValueError:
                            print("Invalid input!")
                            continue
                        else:
                            move = board.play(column, player)
                            if move == AssertionError:
                                print("Invalid column!")
                                continue
                            else:
                                break

                    print(board)

                    if board.is_winner(column, player) == True:
                        return "Player " + str(player_str)+ " won the game!"
                    else:
                        i += 1 # increases the round number
                        continue
                except:
                            print('The column is full.Coose another one')
                            continue
            
        return "The board is full. Draw!"
            



if __name__ == "__main__":
    anotherRound = True 
    while anotherRound == True: # The loop continues until the user say that he/she doesn't want to play anymore 
        x = ConnectFour()
        print(x.play())
        anotherRound = input("Do you want to play another game? [y/n] ")
        if anotherRound ==  "n":
            print("Goodbye!")
            anotherRound = False
        else:
            anotherRound = True
            continue



                                                                                                                               







