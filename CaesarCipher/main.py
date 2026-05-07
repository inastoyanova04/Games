#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Artificial Intelligence Lab Skills
Assignment 6 Code Testing

Author(s): Ida Sterk and Ina Stoyanova (s1124028)
Group: 33
Contributor(s): 
Average hours spent per person: 12
"""
#from package import module as c
from Cipher import Cipher as c 

lyrics = "My name is Luka - I live on the second floor # I live upstairs from you @ Yes, I think you've seen me before"

#create an caesercipher object, build a dictionary, apply the cipher and write the encrypted message in the message.txt file
cc = c.CaesarCipher(lyrics)
cc.build_cipher(5)
cc.apply_cipher(5)
cc.write_message(5)


