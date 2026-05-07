#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Artificial Intelligence Lab Skills
Assignment 2 Hangman

Author(s): Ina Stoyanova (s1124028) and Ida Sterk (s1124414)
Group: 33
Contributor(s): 
Average hours spent per person: 6
"""


import random
import string


file_name = "words.txt"  # the file with all candidate secret words.


def load_words(file_name="words.txt"):
    """
    Returns a list of words loaded from a file. Words are strings of lowercase 
    letters.
    
    Args:
        file_name (str): the file to read words from. Default: "words.txt".
        
    Returns:
        (list): the list of candidate words.
    """
    # Load the file
    in_file = open(file_name, 'r')
    
    # Parse the words
    line = in_file.readline()
    word_list = line.split()

    in_file.close()
    
    return word_list

def get_sectret_word (word_list):
    """
    Returns a string (the sectret word).
    
    Args:
        word_list (list)- a list of candidate words (strings).
        
    Returns:
        sectret_word (string): the word that should be guessed.
    """
    # Randomly choose a word from the list
    sectret_word = random.choice(word_list)
    return sectret_word

def is_word_guessed (secret_word, letters_guessed):
    """
    Returns a boolean which shows whether the word was guessed.
    
    Args:
        sectret_word (string): the word that should be guessed.
        letters_guessed (list): a list of valid letters that were given by the user
        
    Returns:
        guessed (boolean): indicates if the secret_word was guessed.
    """
    # Checks if all letters from the secret word are in the letters_guessed list
    for letter in secret_word:
        if letter not in letters_guessed:
            guessed = False
            break
        else:
            guessed = True
    return guessed

def format_guessed_word(secret_word, letters_guessed):
    """
    Returns a string. Returns how much of the secret_word is guessed so far by the player.
    
    Args:
        sectret_word (string): the word that should be guessed.
        letters_guessed (list): a list of valid letters that were given by the user.
        
    Returns:
        output (string): returns a sequennce of symbols. The letter from the list if it is in the secret word
        and "_" if it is not.
    """
    # Creates an empty string
    output = ""
    
    # Loops of the secret word.
    for letter in secret_word:
        # If the letter is in the letter_guessed list, add it to output
        if letter in letters_guessed:
            output = output + letter + " "
        # If not, add "_" on its place.
        else:
            output = output + "_ "
    return output

def get_available_letters(letters_guessed):
    """
    Returns a string reprsenting all letters from the alpphabet that have not been tried.
    
    Args:
        letters_guessed (list): a list of valid letters that were given by the user.
        
    Returns:
        left (string): all letters that have not been guessed already.
    """
    # Creates a string with all lower case letters from the alphbet
    alphabet = string.ascii_lowercase
    left = ''
    
    # If a letter from the alphabet is not in letters_guessed, adds it to the empty string "left"
    for letter in alphabet:
        if letter not in letters_guessed:
            left = left + letter + " "
    return left

def is_word_match (word, word_guessed):
    """
    Returns a boolean which shows whether a word matches the word that is guessed so far from the user.
    
    Args:
        word (string): a word from word_list.
        
    Returns:
        match (boolean): indicates if the word from word_list is a match.
    """
    # Removes the spaces in word_guessed
    word_new = word_guessed.replace(" ", "")

    # If the length of the words are different, a match is not possible.
    if len(word) != len(word_new):
        return False
    
    # Checks if a letter in word is on the same possicion as the guessed letter in word_guessed.
    for i in range(len(word)):
        if word[i] == word_new[i] or word_new[i] == "_":
            match = True
        else:
            match = False
            break
    
    return match

def show_matches (word_list, word_guessed):
    """

    This function prints potential secret words. In other words, it gives the player a hint. 

    Parameters
    ----------
    word_list : list
        List with all the words that could be the sectret word. 
    word_guessed : string
        The correct letters (0 or more) that have already been guessed. The string looks for example like this "_ell_"


    Returns
    -------
    None

    """

    show_matches = []

    for word in word_list:
        if is_word_match(word, word_guessed) == True:
            show_matches.append(word)

    if len(show_matches) > 100:
        show_matches_100 = show_matches[0:100]
        print("Found too many ( " + str(len(show_matches)) + " ) matches. Here are a few: "  )
        print(*show_matches_100)    
    elif len(show_matches) == 0:
        print("No matches found!")
    else: 
        print("Found " + str(len(show_matches)) + " matches: ")
        print(*show_matches)


def get_unique_letters_in_word(secret_word):
    """
    Returns an int corresponding to the length of a set which consist of all unique letters from the secret word.
    
    Args:
        sectret_word (string): the word that should be guessed.
        
    Returns:
        len(my_set) (int): the number of unique letters in the secret word.
    """
    
    my_set = set()
    for letter in secret_word:
        my_set.add(letter)
    return len(my_set)


def total_score(num_guesses, number_of_unique_letters_in_word):
    """
    Returns an int which shows the final score to the user.
    
    Args:
        num_guesses (int): the numer of remaining guesses.
        number_of_unique_letters_in_word (int): the number of unique letters in the secret word.
        
    Returns:
        total_score (int): the score after the end of the game.
    """
    
    total_score = num_guesses * number_of_unique_letters_in_word
    return total_score
                
            
def hangman(): # main function
    """

    From this function, the other functions are called. 
    It gives the current state (num of guesses left, etc) and asks the user for a letter. 
    The input is then processed. 
    If the word is not yet guessed, the user is asked to input another letter.
    If the word is guessed, or there are no guesses left, the while loop ends and the game is over. 

    Parameters
    ----------
    None


    Returns
    -------
    None

    """
    
    # start values 
    global word_list # the list with all the words
    total_number_of_words = len(word_list)  # number of words that were loaded
    secret_word = get_sectret_word(word_list) # get sectret word
    len_sectet_word = len(secret_word) # length of secret word
    guessing = False
    num_guesses = 6
    num_warnings = 3
    letters_guessed = []

    # print welcoming message
    print("Loading word list from file.")
    print("A total of " + str(total_number_of_words) +  " words were loaded.")
    print(">>>>>>>>>><<<<<<<<<<<")
    print("Welcome to the game Hangman!")
    print("I am thinking of a word that is " + str(len_sectet_word) + " letters long.")


   

    while (guessing == False ): # one round (guessing 1 letter)
        print ("- - - - - - - - - - - - - - - - - - -")

        if num_guesses <1: # ran out of guesses
            print("Oops, you ran out of guesses. The word was: " + secret_word)
            break # end of game

        else: # print overview
            print("You have " + str(num_guesses) + " guess left")
            print("Available letters: " + get_available_letters(letters_guessed) )
            print ("Guessed so far: " + format_guessed_word(secret_word, letters_guessed))

            input_letter = input("Please guess a letter: ") # guess a letter
            input_letter = input_letter.lower() # parse input to lower letters

            # possible actions based on the input
            if input_letter == "#": # exit the game
                print("You have quit the game.")  
                break

            elif input_letter == "*": # get a hint 
                word_guessed = format_guessed_word(secret_word, letters_guessed) #list of letters guessed to right format ('a_b_')
                show_matches(word_list, word_guessed) 

            elif input_letter in letters_guessed: # letter has already been tried
                if num_warnings != 0: # you get a warning and have 1 less warnings left
                    num_warnings = num_warnings - 1
                    print ("Warning! You already guessed this letter. You have " + str(num_warnings) + " warnings left.")
                else: # you get a warning. Your number of guessses left decreases by one. The warning counter is reset.
                    num_guesses = num_guesses - 1 
                    num_warnings = 3
                    print ("Warning! You already guessed this letter. You have " + str(num_warnings) + " warnings left.")

            elif len(input_letter) == len(secret_word): # user trues ti guess the whole word at once
                if input_letter == secret_word: # correct, user wins!
                    print("Congratulations, you won!\nYour total score for this game is: " + str(total_score(num_guesses, get_unique_letters_in_word(secret_word))))
                    break
                else: # incorrect, user loses
                    print("Oops, you lost the game. The word was: " + secret_word)
                    break

            elif len(input_letter) != 1: # invalid input, lenght of input is not equel to lengh secret word and also not equal to 1
                if num_warnings != 0:
                    num_warnings = num_warnings - 1
                    print ("Warning! This input is invalid. You have " + str(num_warnings) + " warnings left.")
                else:
                    num_guesses = num_guesses - 1
                    num_warnings = 3
                    print("Warning! This input is invalid. You have "+ str(num_warnings) + " warnings left.")
        

            elif input_letter in secret_word: # the guessed letter is in the secret word
                letters_guessed.append(input_letter)
                guessing = is_word_guessed(secret_word,letters_guessed)
                if guessing == False: # correct letter, but not yet the whole secret word
                    print ("Good guess!")                  
                else: # the whole secret word is guessed, congratulations!
                    print("Congratulations, you won!\nYour total score for this game is: " + str(total_score(num_guesses, get_unique_letters_in_word(secret_word)))) 
                    break
                
            elif (input_letter in string.ascii_lowercase): # valid letter, but not in the secret word
                if input_letter in "aeuoi": # vowel
                    num_guesses = num_guesses - 2    
                else:
                    num_guesses = num_guesses - 1 # consonant
                letters_guessed.append(input_letter)
                print ("That letter is not in the word")

            else: # invalid letter
                if num_warnings != 0: # warning counter decreases with 1
                    num_warnings = num_warnings - 1
                    print ("Warning! This letter is invalid. You have " + str(num_warnings) + " warnings left.")
                else:
                    num_guesses = num_guesses - 1 # number of guesses left decreases with 1, number of warnings is reset to 3
                    num_warnings = 3
                    print("Warning! This letter is invalid. You have "+ str(num_warnings) + " warnings left.")
        


    
if __name__ == "__main__":


    word_list = load_words() # create list with words
    
    play = "y" 
    while play == "y": # while loop such that the player can play multiple games
        hangman()
        print(">>>>><<<<<")
        play = input("Do you want to play another game? [y/n] ")

    print("Goodbye!") # if the player answers with n (no), the program ends
    


    