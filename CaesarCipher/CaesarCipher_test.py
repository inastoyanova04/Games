import unittest
from Cipher import CaesarCipher

class TestSum ( unittest . TestCase ):
    #test class
    def test_apply_cipher(self):
        """
        Ensures that the apply_cipher() works properly
        
        Args:
        self(TestSum): the object

        Returns:
        None
        """
        cipher = CaesarCipher("Hi, there.")
        cipher.apply_cipher(3)
        self.assertEqual(cipher.get_text(),"Kl, wkhuh.")
        
    def test_build_cipher_zero(self):
        """
        Ensures that the build_cipher() works properly. The dictionary should not be changed after applying a zero
        shift
        
        Args:
        self(TestSum): the object

        Returns:
        None
        """
        cipher = CaesarCipher("z")
        cipher.build_cipher(0)
        self.assertEqual(cipher.get_text(),"z")
        
    def test_build_cipher_n(self):
        """
        Ensures that the build_cipher() works properly. The values in the dictionary should be changed after
        applying an n shift
        
        Args:
        self(TestSum): the object

        Returns:
        None
        """
        cipher = CaesarCipher("o")
        cipher.build_cipher(3)
        cipher.apply_cipher(3)
        self.assertEqual(cipher.get_text(),"r")
        
    def test_build_unique(self):
        """
        Ensures that the build_cipher() works properly. All values in the dictionary should be unique
        
        Args:
        self(TestSum): the object

        Returns:
        None
        """
        cipher = CaesarCipher("z")
        dictionary = cipher.build_cipher(3)
        values = list(dictionary.values())
        for v in values:
            self.assertEqual(values.count(v),1)
            
    def test_decrypt_message(self):
        """
        Ensures that the decrypt_message() works properly. It should give the best decryption
        
        Args:
        self(TestSum): the object

        Returns:
        None
        """
        cipher = CaesarCipher("I want to fly away.")
        cipher.apply_cipher(3)
        combination = (23,'I want to fly away.')
        assert cipher.decrypt_message() == combination
        
if __name__ == '__main__':
    unittest . main ()