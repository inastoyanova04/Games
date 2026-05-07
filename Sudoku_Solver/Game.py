from Field import Field
class Game:

    def __init__(self, sudoku):
        self.sudoku = sudoku
        self.ac3_steps = 0  # Counter for AC-3 operations

    def show_sudoku(self):
        print(self.sudoku)
    

    def solve(self, option: int):
        """
        Implementation of the AC-3 algorithm for Sudoku solving.
        @param option: Determines the order of the queue given a heuristic.
        @return boolean, evaluation: True if the constraints can be satisfied, False otherwise
        """
        
        def heuristic_minimum_remaining_values(tuple_i = tuple[Field, Field]):
            """
            Implemetation of the minimum remaining value heuristic
            @param tuple: Arc
            @return: First fields's domain size'
            """
            if tuple_i[0].get_domain_size() == 0: #if value of field is given, put the contraint on this variable at the end of the queueu
                return 99999999
            return tuple_i[0].get_domain_size()
        
        def arc_to_finalised(tuple_i: tuple[Field, Field]):
            """
            Implemetation of the arc to finalised field heuristic
            @param tuple: Arc
            @return: True if the field has a fixed valu, False otherwise
            """
            return tuple_i[1].is_finalized()

        # Initialize all arcs based on neighbors
        agenda: list[tuple[Field, Field]] = []
        for row in self.sudoku.get_board():
            for field in row:
                agenda.extend(field.get_neighbours())# Add all constraints for the field
    
        evaluation = 0
        while len(agenda) != 0:
            evaluation += 1
    
            # Sort the agenda/queue given a heuristic
            if int(option) == 1:
                agenda = sorted(agenda, key=heuristic_minimum_remaining_values, reverse = True)
            elif int(option) == 2:
                agenda = sorted(agenda, key = arc_to_finalised)
                
            constraint = agenda.pop() # Take  constraint from the queue
    
            value_B = constraint[1].get_value()
            
            if value_B != 0: # If Field B is set (i.e. not 0), remove its value from Field A's domain
                    
                if constraint[0].remove_from_domain(value_B):
                    # Check if the constraint could be satisfied
                    if constraint[0].get_domain_size() == 0:
                        return False, evaluation
                    
                    # Add arc (field _ ,field A) to agenda
                    for neighbor in constraint[0].get_neighbours():
                        if (neighbor[1],neighbor[0]) not in agenda:
                            agenda.append((neighbor[1],neighbor[0]))
                        
        return True, evaluation
    
    
                

    def valid_solution(self):
        """
        Checks the validity of a sudoku solution
        @return: true if the sudoku solution is correct
        """
        grid = self.sudoku.get_board()

        #check row 
        for row in grid:
            values = list(set())
            for field in row:
                values.append(field.get_value()) #add all values of fields in row to set
            if sorted(values) != [1,2,3,4,5,6,7,8,9]:
                return False

        
        #check column 
        for col in range(9):
            values = list(set())
            for row in range(9):
                values.append(grid[row][col].get_value()) #add all fields in col to values (set)
            if sorted(values) != [1,2,3,4,5,6,7,8,9]:
                return False
                

        #checking block
        for start_row in range(0, 9, 3): 
            for start_col in range(0, 9, 3):  # top-left corner of each 3x3 block
                block_fields = [ #creating a block list
                    grid[start_row + row][start_col + col].get_value()
                    for row in range(3) for col in range(3) ]
                values = list(set(block_fields))
                if sorted(values) != [1,2,3,4,5,6,7,8,9]:
                    return False

        return True



