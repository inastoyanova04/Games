import unittest
from Cipher import SubstitutionCipher

class TestSum ( unittest . TestCase ):
    def test_build_cipher_seed(self):
        #I really don't get what I am supposed to do here. The idea is that the key is different everytime right?
        return None

    def test_build_unique(self):
        """
        Tests whether the values in the cipher dictionary are unique
        
        Args:
        self(TestSum): the object

        Returns:
        None
        """
        subcipher = SubstitutionCipher("Hey! Are the keys unique?")
        values = []
        for value in subcipher.map.values():
            values.append(value)
            assert value not in values, "Value is not unique"

    def test_build_numbers(self):
        """
        Tests whether  a number stays the same number.

        Args:
        self(TestSum): the object

        Returns:
        None
        """
        subcipher = SubstitutionCipher("123456789")
        assert subcipher.get_text() == "123456789", "Numbers do not stay the same!"

    def test_decrypt_message(self):
        """
        Tests whether the decrypt function can decrypt an encrypted message

        Args:
        self(TestSum): the object

        Returns:
        None
        """
        subcipher = SubstitutionCipher("Hello, can you read this? #cool")
        decoded = subcipher.decrypt_message(subcipher.key)
        assert decoded == "Hello, can you read this? #cool", "The encrypted message cannot be deciphered with the key"


if __name__ == '__main__':
    unittest . main ()