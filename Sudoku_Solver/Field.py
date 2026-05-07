class Field:
    
    # region constructors
    def __init__(self, *args):

        self.value = 0
        self.domain = []
        # A list of all the fields that this field is constrained by
        self.neighbours = []

        # Constructor in case the field is unknown
        if len(args) == 0:
            for i in range(1, 10):
                self.domain.append(i) #domain

        # Constructor in case the field is known, i.e., it contains a value
        if len(args) == 1:
            self.value = args[0]
            self.domain = [] #domain

    def is_finalized(self):
        """
        Has this field been set to a non-zero value? If so then it is finalized.
        @return: Boolean indicating if the field is finalized.
        """
        return self.value != 0

    def get_value(self):
        return self.value

    def set_value(self, value):
        self.value = value

    def set_neighbours(self, neighbours):
        self.neighbours = neighbours

    def get_neighbours(self):
        return self.neighbours

    def get_other_neighbours(self, b):
        """
        Return all neighbours of this field except neighbour b
        @param b:
        @return: All neighbors of this Field except b
        """
        new_neighbours = self.neighbours
        new_neighbours.remove(b)
        return new_neighbours

    def get_domain(self):
        return self.domain

    def get_domain_size(self):
        return len(self.domain)

    def remove_from_domain(self, value): #edited function, because it threw an error if the value was not in the domain, and else returned nothing
        """
        Removes the given value from the domain, and possibly assigns the last value to the field
        @param value: value to remove
        @return: true if the value was removed
        """
        if value in self.domain:
            self.domain.remove(value)
            if len(self.domain) == 1:
                self.set_value(self.domain[0])
            return True
        else:
            return False

    def __str__(self):
        """
        Displays non-finalized fields with a period, otherwise displays the finalized value
        """
        return "." if self.value == 0 else str(self.value)
