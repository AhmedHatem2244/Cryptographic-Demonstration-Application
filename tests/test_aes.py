
from modern.aes_gcm import (
    generate_aes_key,
    encrypt_aes_gcm,
    decrypt_aes_gcm
)

# Generate AES-128 Key
key = generate_aes_key()

assert len(key) == 16

message = "HELLO WORLD"

# Encryption
nonce, ciphertext = encrypt_aes_gcm(message, key)

print("========== AES-128-GCM ENCRYPTION ==========")

print("Original Message:", message)
print("AES Key:", key.hex().upper())
print("Key Size:", len(key) * 8, "Bits")
print("Nonce:", nonce)
print("Ciphertext + Tag:", ciphertext)

# Decryption
recovered = decrypt_aes_gcm(nonce, ciphertext, key)

print("\nRecovered Message:", recovered)

assert recovered == message


# Test 1: Wrong Key
print("\n========== WRONG KEY TEST ==========")

wrong_key = generate_aes_key()

try:
    decrypt_aes_gcm(nonce, ciphertext, wrong_key)
    print("Test Failed: Wrong key was accepted!")

except ValueError:
    print("Test Passed: Wrong key rejected!")


# Test 2: Modified Ciphertext
print("\n========== MODIFIED CIPHERTEXT TEST ==========")

modified_bytes = bytearray.fromhex(ciphertext)

modified_bytes[0] ^= 1

modified_ciphertext = modified_bytes.hex().upper()

try:
    decrypt_aes_gcm(nonce, modified_ciphertext, key)
    print("Test Failed: Modified data was accepted!")

except ValueError:
    print("Test Passed: Modified data rejected!")


print("\nAll AES-128-GCM tests completed.")
