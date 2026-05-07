# -*- coding: utf-8 -*-
"""
Created on Fri Oct 13 12:49:40 2023

@author: Ina
"""
# First, I am importing the io module because I will use it further to write in a file.
import io

# This function turns the entered four-digit number into a list of one digit numbers. It returns a list of one-digit numbers.
def number_to_list(number):
    number_l = [1,1,1,1]
   
# I am using a for-loop in order to replace the ones from the list with the digits from the input.
    for i in range(4):
        number_l.remove(1)
        if i == 0:
            number_l.append(number//1000)
        elif i == 1:
            number_l.append((number%1000)//100)
        elif i == 2:
            number_l.append((number%100)//10)
        else:
            number_l.append(number%10)
            
    return number_l


#This function checks if all numbers from the list are different and returns the boolen function "different_digits".
def different_digits (number_l):
 
# I am using if-else statement to check if one of the numbers is equal to another one.
    if number_l[0]==number_l[1] or number_l[0]==number_l[2] or number_l[0]==number_l[3] or number_l[1]==number_l[2] or number_l[1]==number_l[3] or number_l[2]==number_l[3]:
       print ("The digits of your number should be different.")
       different_digits = False
    else:
       different_digits = True
        
    return different_digits
        

# This function generates a correct number.
def correct_number(player):
    correct_number = False
        
    while correct_number == False:
        try:
# While correct_number is false, it keeps asking the user for a number and creates a list, using the function "number_to_list".
            a = int(input(player+", give a four digit number. "))
            number_to_list(a)
            
# Here, I am checking whether the number is with four digits.          
            if a<1000 or a>9999:
                print ("The number should be with four digits.")
                correct_number = False
                continue
            
# Here, I am checking whether all digits are differnt, using the "different_digits" function.
            if different_digits(number_to_list(a)) == False:
                correct_number = False
                continue
# If all statements are false and there is no error, the while-loop will stop and the function will return a list of one-digit numbers.
            else:
               correct_number = True

# If the user type the number whith letters, it returns a ValueError
        except ValueError:
            print("The given number should not include letters.")
            correct_number == False
    number_x = number_to_list(a)
    return number_x


# Here, I am explaining the rules of the game and the game starts by asking the first player for a number and check if it is correct.
number_n = correct_number("Navigator")

# I am opening a file called "bulls_and_cows" with permission to write.
file = io.open('bulls_cows.txt', 'w')

# I am using a for-loop in order to put the input of the Navigator upper in the console by printing empty lines. In this way, the second player will not see the first number.
for i in range(20):
    print()
    
print ("Now the gueser should try to guess the number of the navigator")
number_g = correct_number("Guesser")

# The while-loop allowes the second player to generate different words till it is the same as the Navigator's number. It will also show the number of the bulls and the cows.
while number_g != number_n:

# In the beginning of each new cycle, the sum of the bulls and the cows is equal to 0.
    sum_b = 0
    sum_c = 0
    
# I am using for-loops to check each number from the list of the guesser with each number from the list of the navigator.
    for i in range(4):
        bulls = 0
        cows = 0
        for p in range(4):
            if number_g[i]==number_n[p]:           
# If the number and the positions are same, then it is a bull. If only the number is the same, then it is a cow.
                if i == p:
                    bulls =+ 1
                else:
                    cows =+ 1
# This are sums of the bulls and the cows for the guesser's number.
        sum_b = sum_b+bulls
        sum_c = sum_c+cows
    print("There are "+str(sum_c)+" cows and "+str(sum_b)+" bulls.")
    result = ("There are "+str(sum_c)+" cows and "+str(sum_b)+" bulls.")
    
# I am adding the guesser's number and the sums of the bulls and cows to the file.
    file = io.open('bulls_cows.txt', 'a')
    file.writelines(str(number_g[0])+ str(number_g[1])+ str(number_g[2])+ str(number_g[3])+" "+result+"\n")

# It continues to ask the guesser for a new number till it is not the same as the navigator's one.
    number_g = correct_number("Guesser")
    
# It also adds the guessed number to the list
file = io.open('bulls_cows.txt', 'a')
file.writelines(str(number_g[0])+ str(number_g[1])+ str(number_g[2])+ str(number_g[3])+" "+result+"\n")

# The code prints congratulations and all different tries of the Guesser.
print ("Congrats, you guessed the number!")

# The code reads from file and prints all Guesser"s tries.
print("These are your tries:")
file = io.open('bulls_cows.txt', 'r')
line = file.readline()
while line != "":
    print(line)
    line = file.readline()
#I am closing the file.
file.close()
    


