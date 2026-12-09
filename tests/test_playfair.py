
import unittest

from classical.playfair import (
    encrypt_playfair,
    decrypt_playfair,
    create_matrix,
    prepare_text
)


class TestPlayfair(unittest.TestCase):

    def test_matrix_size(self):
        matrix = create_matrix("MONARCHY")

        self.assertEqual(len(matrix), 5)

        for row in matrix:
            self.assertEqual(len(row), 5)

    def test_matrix_has_unique_letters(self):
        matrix = create_matrix("MONARCHY")

        letters = ""

        for row in matrix:
            for char in row:
                letters += char

        self.assertEqual(len(letters), 25)
        self.assertEqual(len(set(letters)), 25)

    def test_first_encryption_example(self):
        result = encrypt_playfair("INSTRUMENTS", "MONARCHY")

        self.assertEqual(result, "GATLMZCLRQXA")

    def test_second_encryption_example(self):
        result = encrypt_playfair("HELLO WORLD", "MONARCHY")

        self.assertEqual(result, "CFSUPMVNMTBZ")

    def test_decryption(self):
        ciphertext = encrypt_playfair("INSTRUMENTS", "MONARCHY")

        result = decrypt_playfair(ciphertext, "MONARCHY")

        self.assertEqual(result, "INSTRUMENTSX")

    def test_repeated_letters(self):
        pairs = prepare_text("BALLOON")

        self.assertEqual(pairs, ["BA", "LX", "LO", "ON"])

    def test_j_becomes_i(self):
        pairs = prepare_text("JAMES")

        self.assertEqual(pairs, ["IA", "ME", "SX"])

    def test_invalid_odd_ciphertext(self):
        with self.assertRaises(ValueError):
            decrypt_playfair("ABC", "MONARCHY")


if __name__ == "__main__":
    unittest.main()
