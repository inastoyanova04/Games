# this is the module Cipher
import load_words
import string
import random


class Cipher(object):
    # constructor + getters + setter
    def __init__(self, text):
        """
        Creates a Cipher object
        
        Args:
        self(Cipher): the object
        text(str): text

        Returns:
        None
        """
        self.__text = text
        self.__valid_words = load_words.load_words()

    def get_text(self):
        """
        Returns the text assigned to the Cipher object
        
        Args:
        self(Cipher): the object

        Returns:
        self.__text(str): text
        """
        return self.__text

    def get_valid_words(self):
        """
        Returns a list with all words from the words.txt file
        
        Args:
        self(Cipher): the object

        Returns:
        self.__valid_words(list): list with all words from the words.txt file
        """
        return self.__valid_words

    def set_text(self, new_text):
        """
        Sets a new text to the given object
        
        Args:
        self(Cipher): the object

        Returns:
        None
        """
        self.__text = new_text

class CaesarCipher(Cipher):
    #the CaesarCipher class extends the Cipher class and inherits its constructor, getters and setter
    
    
    def build_cipher(self, shift):
        """
        Creates a new dictionary corresponding to the applied shift
        
        Args:
        self(CaesarCipher): the object
        shift(int): integer, representing with how much every letter should be moved
        
        Returns:
        initial_map(dict): a dictionary representing the new mapping of the letters
        """
        
        alphabet_lowercase = string.ascii_lowercase #creates a string with the lowercase letters from the alphabet
        alphabet_uppercase = string.ascii_uppercase #creates a string with the uppercase letters from the alphabet
        punctuation = string.punctuation + " "#creates a list with all possible punctuation signs
        
        #creates 3 different dictionaries that maps every letter or sign to itself
        initial_map_l = {let: let for let in alphabet_lowercase} 
        initial_map_u = {let: let for let in alphabet_uppercase}
        initial_map_p = {p: p for p in punctuation}

        #checks if the shift is bigger than 26
        if shift > 26:
            shift = shift % 26
            
        #moves the values in the dictionary with respect to the shift
        for i in range(26):
            if (shift + i) < 26:
                initial_map_l[alphabet_lowercase[i]] = alphabet_lowercase[shift+i]
            else: # if it is out of bounds, it should start from the beginning
                initial_map_l[alphabet_lowercase[i]] = alphabet_lowercase[shift+i-len(alphabet_lowercase)]

        #moves the values in the dictionary with respect to the shift    
        for i in range(len(alphabet_uppercase)):
            if (shift + i) < len(alphabet_uppercase):
                initial_map_u[alphabet_uppercase[i]] = alphabet_uppercase[shift+i]
            else: # if it is out of bounds, it should start from the beginning
                initial_map_u[alphabet_uppercase[i]] = alphabet_uppercase[shift+i-len(alphabet_uppercase)]

        #combains the three dictionaries in a new one by updating the first one    
        initial_map_l.update(initial_map_u)
        initial_map_l.update(initial_map_p)
        initial_map = initial_map_l

        return initial_map

    def apply_cipher(self, shift):
        """
        Applies the new dictionary to the text of the given object. Encryption/decryption of the text of the object
        
        Args:
        self(CaesarCipher): the object
        shift(int): integer, representing with how much every letter should be moved

        Returns:
        None
        """
        dictionary = self.build_cipher(shift) #creates a dictionary, using the previous method
        text = ""
        for letter in self.get_text():
            text = text + dictionary[letter] #appends the text string with corresonding new letters
            
        self.set_text(text)
        return text

    def decrypt_message(self):
        """
        Returns a tuple with the best shift that should be applied to the text of the given object
        in order to be decrypted.
        
        Args:
        self(CaesarCipher): the object

        Returns:
        (best_shift, text)(tuple): tuple of the best shift and the decrypted message
        """
        punctuation = string.punctuation + " "
        original  = self.get_text()
        sentence = original #creates a copy of the text of the object because it will be changed afterwords
        
        for p in punctuation:
            if p in sentence:
                sentence.replace(p, "") #removes the punctuation
        sentence = sentence.lower() #makes all words with small letters
        
        l = list(sentence.split(' ')) #creates a list consiting of all words in self.get_text() with lowercase letters
        list_counts = [] #a list that stores the number of words from the sentence that valid after apllying all possible shifts
        
        for shift in range(1, 26):
            count = 0
            for word in l:
                self_s = CaesarCipher(word) #creates a new CaesarCipher with the every word from the list
                self_s.apply_cipher(shift)
                if self_s.get_text() in self_s.get_valid_words(): #the count is increased with 1 if the word is in self.__valid
                    count = count + 1
            list_counts.append(count) #after it checked if the words from the sentence are in valid after apllying the shift, it appends the count
            
        best_shift = (list_counts.index(max(list_counts))) + 1 #finds the largerst number in the list
        self.apply_cipher(best_shift) #applies the best shift
        text = self.get_text()
        return (best_shift, text)

    def write_message(self, shift):
        """
        Writes a message in the message.txt file
        
        Args:
        self(CaesarCipher): the object
        shift(int): integer, representing with how much every letter should be moved

        Returns:
        None
        """
        f = open("message.txt", "w")
        self.apply_cipher(shift)
        decrypted = self.get_text()
        f.write(decrypted)
        f.close()

class SubstitutionCipher(Cipher):

    def __init__ (self,text):
        """
        Creates a SubstitutionCipher object. It uses the super __init__. The constructor calls the build_cipher function. It returns the key as an output argument. 
        
        Args:
        self(Cipher): the object
        text(str): text

        Returns:
        None
        """
        super().__init__(text)
        build = self.build_cipher()
        self.map = build[0]
        self.key = build[1]
        print("Key: " + self.write_message())


    def build_cipher(self):
        """
        Creates a cipher (dictionary) and a key.
        
        Args:
        self(SubstitutionCipher): the object

        Returns:
        tuple. The first element is the cipher, the second the key
        """
        alphabet_lowercase = list(string.ascii_lowercase)
        alphabet_uppercase = list(string.ascii_uppercase)
        
        map_l = {let: let for let in alphabet_lowercase}
        map_u = {let: let for let in alphabet_uppercase}

        for i in range(len(alphabet_lowercase)):
            #lowercase
            random_letter = random.choice(alphabet_lowercase)
            map_l[string.ascii_lowercase[i]] = random_letter
            alphabet_lowercase.remove(random_letter)
            #uppercase
            random_letter = random.choice(alphabet_uppercase)
            map_u[string.ascii_uppercase[i]] = random_letter
            alphabet_uppercase.remove(random_letter)


        map_l.update(map_u)
        map_l.update({" ":" "})
        map_dict = map_l

        key = ''.join(map_dict.values())

        return (map_dict, key)
    
    def apply_cipher(self):
        """
        Applies the cipher. In other words, it encrypts the message.
        
        Args:
        self(SubstitutionCipher): the object

        Returns:
        encoded_text(str): the encrypted text
        """
        encoded_text = ""
        for letter in self.get_text():
            if letter in self.map:
                encoded_text = encoded_text + self.map[letter]
            else: encoded_text = encoded_text + letter
        self.set_text(encoded_text)
        return encoded_text
    
    def decrypt_message(self, key):
        """
        Decrypts a message using the key
        
        Args:
        self(SubstitutionCipher): the object
        key(str): string of letters

        Returns:
        decoded_text(str): the decrypted text
        """
                
        encoded_text = self.get_text()
        dict = {let: let for let in key}
        original_letters = string.ascii_lowercase + string.ascii_uppercase + " "
        i = 0
        for encoded_letter in dict.values():
            dict[encoded_letter] = original_letters[i]
            i+= 1
        
        decoded_text = ""
        for letter in encoded_text:
            if letter in dict:
                decoded_text = decoded_text + dict[letter]
            else: decoded_text = decoded_text + letter
        self.set_text(decoded_text)

        return decoded_text
    
    def write_message(self):
        """
        Writes a message in the message.txt file
        
        Args:
        self(SubstitutionCipher): the object

        Returns:
        key(str): string of letters
        """
        f = open("message_sc.txt", "w")
        self.apply_cipher()
        encrypted = self.get_text()
        f.write(encrypted)
        f.close()
        return self.key


