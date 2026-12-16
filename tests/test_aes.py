import unittest

from modern.aes_gcm import (
    generate_aes_key,
    encrypt_aes_gcm,
    decrypt_aes_gcm,
)


class TestAESGCM(unittest.TestCase):

    def setUp(self):
        self.key = generate_aes_key()

    def test_key_generation(self):
        self.assertIsInstance(self.key, bytes)
        self.assertEqual(len(self.key), 16)

    def test_encryption_and_decryption(self):
        message = "HELLO WORLD"
        nonce, ciphertext = encrypt_aes_gcm(message, self.key)
        recovered = decrypt_aes_gcm(nonce, ciphertext, self.key)
        self.assertEqual(recovered, message)

    def test_second_example(self):
        message = "Ahmed 34d43#9A"
        nonce, ciphertext = encrypt_aes_gcm(message, self.key)
        recovered = decrypt_aes_gcm(nonce, ciphertext, self.key)
        self.assertEqual(recovered, message)

    def test_empty_message(self):
        nonce, ciphertext = encrypt_aes_gcm("", self.key)
        self.assertEqual(decrypt_aes_gcm(nonce, ciphertext, self.key), "")

    def test_wrong_key_rejected(self):
        nonce, ciphertext = encrypt_aes_gcm("HELLO WORLD", self.key)
        wrong_key = generate_aes_key()
        with self.assertRaises(ValueError):
            decrypt_aes_gcm(nonce, ciphertext, wrong_key)

    def test_modified_ciphertext_rejected(self):
        nonce, ciphertext = encrypt_aes_gcm("HELLO WORLD", self.key)
        modified = bytearray.fromhex(ciphertext)
        modified[0] ^= 1
        with self.assertRaises(ValueError):
            decrypt_aes_gcm(nonce, modified.hex().upper(), self.key)

    def test_wrong_nonce_rejected(self):
        nonce, ciphertext = encrypt_aes_gcm("HELLO WORLD", self.key)
        modified_nonce = bytearray.fromhex(nonce)
        modified_nonce[0] ^= 1
        with self.assertRaises(ValueError):
            decrypt_aes_gcm(modified_nonce.hex().upper(), ciphertext, self.key)


if __name__ == "__main__":
    unittest.main()
