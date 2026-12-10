
# ==========================================
# CRYPTOGRAPHIC DEMONSTRATION APPLICATION
# ==========================================

from classical.caesar import (
    encrypt_caesar,
    decrypt_caesar
)

from classical.monoalphabetic import (
    encrypt_monoalphabetic,
    decrypt_monoalphabetic
)

from classical.playfair import (
    encrypt_playfair,
    decrypt_playfair
)

from classical.transposition import (
    encrypt_rail_fence,
    decrypt_rail_fence
)

from modern.des import (
    encrypt_des,
    decrypt_des
)

from modern.aes_gcm import (
    generate_aes_key,
    encrypt_aes_gcm,
    decrypt_aes_gcm
)

from modern.rsa import (
    generate_rsa_keys,
    encrypt_rsa,
    decrypt_rsa
)

from modern.hybrid import (
    encrypt_hybrid,
    decrypt_hybrid
)

from modern.sha256 import hash_message

from modern.hmac_sha256 import (
    generate_hmac,
    verify_hmac
)


# ==========================================
# CAESAR CIPHER MENU
# ==========================================

def caesar_menu():
    while True:
        print("\n===== CAESAR CIPHER =====")
        print("1. Encrypt")
        print("2. Decrypt")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter your message: ")
            key = input("Enter shift key: ")

            try:
                key = int(key)
                result = encrypt_caesar(message, key)
                print("\nCiphertext:", result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            message = input("Enter ciphertext: ")
            key = input("Enter shift key: ")

            try:
                key = int(key)
                result = decrypt_caesar(message, key)
                print("\nDecrypted message:", result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break

        else:
            print("Invalid choice. Try again.")


# ==========================================
# MONOALPHABETIC CIPHER MENU
# ==========================================

def monoalphabetic_menu():
    while True:
        print("\n===== MONOALPHABETIC CIPHER =====")
        print("1. Encrypt")
        print("2. Decrypt")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter your message: ")
            key = input("Enter substitution key: ")

            try:
                result = encrypt_monoalphabetic(message, key)
                print("\nCiphertext:", result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            message = input("Enter ciphertext: ")
            key = input("Enter substitution key: ")

            try:
                result = decrypt_monoalphabetic(message, key)
                print("\nDecrypted message:", result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break

        else:
            print("Invalid choice. Try again.")


# ==========================================
# PLAYFAIR CIPHER MENU
# ==========================================

def playfair_menu():
    while True:
        print("\n===== PLAYFAIR CIPHER =====")
        print("1. Encrypt")
        print("2. Decrypt")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter your message: ")
            key = input("Enter keyword: ")

            try:
                result = encrypt_playfair(message, key)
                print("\nCiphertext:", result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            message = input("Enter ciphertext: ")
            key = input("Enter keyword: ")

            try:
                result = decrypt_playfair(message, key)
                print("\nDecrypted message:", result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break

        else:
            print("Invalid choice. Try again.")


# ==========================================
# RAIL FENCE CIPHER MENU
# ==========================================

def transposition_menu():
    while True:
        print("\n===== RAIL FENCE CIPHER =====")
        print("1. Encrypt")
        print("2. Decrypt")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter your message: ")
            key = input("Enter number of rails: ")

            try:
                key = int(key)
                result = encrypt_rail_fence(message, key)
                print("\nCiphertext:", result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            message = input("Enter ciphertext: ")
            key = input("Enter number of rails: ")

            try:
                key = int(key)
                result = decrypt_rail_fence(message, key)
                print("\nDecrypted message:", result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break

        else:
            print("Invalid choice. Try again.")


# ==========================================
# DES CIPHER MENU
# ==========================================

def des_menu():
    while True:
        print("\n===== DES CIPHER =====")
        print("1. Encrypt")
        print("2. Decrypt")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter your message: ")
            key = input("Enter DES key (8 characters): ")

            try:
                result = encrypt_des(message, key)
                print("\nCiphertext (HEX):")
                print(result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            ciphertext = input("Enter ciphertext (HEX): ")
            key = input("Enter DES key (8 characters): ")

            try:
                result = decrypt_des(ciphertext, key)
                print("\nDecrypted message:")
                print(result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break

        else:
            print("Invalid choice. Try again.")


# ==========================================
# AES-128-GCM MENU
# ==========================================

def aes_gcm_menu():
    while True:
        print("\n===== AES-128-GCM CIPHER =====")
        print("1. Encrypt")
        print("2. Decrypt")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter your message: ")

            try:
                key = generate_aes_key()

                nonce, ciphertext = encrypt_aes_gcm(
                    message,
                    key
                )

                print("\n===== AES-128-GCM ENCRYPTION =====")
                print("Original Message:", message)
                print("AES Key (HEX):", key.hex().upper())
                print("Key Size: 128 Bits (16 Bytes)")
                print("Nonce (HEX):", nonce)
                print("Ciphertext + Tag (HEX):", ciphertext)

                print("\nSave the Key, Nonce and Ciphertext.")
                print("They are required for decryption.")

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            key_hex = input("Enter AES-128 Key (HEX): ")
            nonce_hex = input("Enter Nonce (HEX): ")
            ciphertext_hex = input("Enter Ciphertext (HEX): ")

            try:
                key = bytes.fromhex(key_hex)

                result = decrypt_aes_gcm(
                    nonce_hex,
                    ciphertext_hex,
                    key
                )

                print("\n===== AES-128-GCM DECRYPTION =====")
                print("Decrypted Message:", result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break

        else:
            print("Invalid choice. Try again.")


# ==========================================
# RSA CIPHER MENU
# ==========================================

def rsa_menu():
    print("\nGenerating RSA-2048 Keys...")

    try:
        private_key, public_key = generate_rsa_keys()
        print("RSA Keys Generated Successfully!")

    except (ValueError, TypeError) as error:
        print("Error:", error)
        return

    while True:
        print("\n===== RSA CIPHER =====")
        print("1. Encrypt")
        print("2. Decrypt")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter your message: ")

            try:
                ciphertext = encrypt_rsa(
                    message,
                    public_key
                )

                print("\n===== RSA ENCRYPTION =====")
                print("Original Message:", message)
                print("Ciphertext (HEX):")
                print(ciphertext)

                print("\nEncryption completed successfully!")

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            ciphertext = input("Enter ciphertext (HEX): ")

            try:
                plaintext = decrypt_rsa(
                    ciphertext,
                    private_key
                )

                print("\n===== RSA DECRYPTION =====")
                print("Decrypted Message:", plaintext)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break

        else:
            print("Invalid choice. Try again.")


# ==========================================
# HYBRID ENCRYPTION MENU
# ==========================================

def hybrid_menu():
    print("\nGenerating RSA-2048 Keys for Hybrid Encryption...")

    try:
        private_key, public_key = generate_rsa_keys()
        print("RSA Keys Generated Successfully!")

    except (ValueError, TypeError) as error:
        print("Error:", error)
        return

    encrypted_data = None

    while True:
        print("\n===== HYBRID ENCRYPTION =====")
        print("1. Encrypt")
        print("2. Decrypt")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter your message: ")

            try:
                encrypted_data = encrypt_hybrid(
                    message,
                    public_key
                )

                print("\n===== HYBRID ENCRYPTION RESULT =====")
                print("Original Message:", message)

                print(
                    "Encrypted AES Key (HEX):",
                    encrypted_data["encrypted_aes_key"]
                )

                print("Nonce (HEX):", encrypted_data["nonce"])

                print(
                    "Ciphertext (HEX):",
                    encrypted_data["ciphertext"]
                )

                print("\nEncryption completed successfully!")

            except (ValueError, TypeError) as error:
                encrypted_data = None
                print("Error:", error)

        elif choice == "2":
            if encrypted_data is None:
                print("\nPlease encrypt a message first.")
                continue

            try:
                decrypted_message = decrypt_hybrid(
                    encrypted_data["encrypted_aes_key"],
                    encrypted_data["nonce"],
                    encrypted_data["ciphertext"],
                    private_key
                )

                print("\n===== HYBRID DECRYPTION =====")
                print("Decrypted Message:", decrypted_message)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break

        else:
            print("Invalid choice. Try again.")


# ==========================================
# SHA-256 MENU
# ==========================================

def sha256_menu():
    while True:
        print("\n===== SHA-256 HASHING =====")
        print("1. Generate SHA-256 Hash")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter your message: ")

            try:
                result = hash_message(message)

                print("\n===== SHA-256 RESULT =====")
                print("Original Message:", message)
                print("SHA-256 Hash:", result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break

        else:
            print("Invalid choice. Try again.")


# ==========================================
# HMAC-SHA256 MENU
# ==========================================

def hmac_menu():
    while True:
        print("\n===== HMAC-SHA256 =====")
        print("1. Generate HMAC")
        print("2. Verify HMAC")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter your message: ")
            key = input("Enter your secret key: ")

            try:
                result = generate_hmac(
                    message,
                    key.encode("utf-8")
                )

                print("\n===== HMAC-SHA256 RESULT =====")
                print("Original Message:", message)
                print("HMAC:", result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            message = input("Enter your message: ")
            key = input("Enter your secret key: ")
            received_hmac = input("Enter received HMAC: ")

            try:
                is_valid = verify_hmac(
                    message,
                    key.encode("utf-8"),
                    received_hmac
                )

                print("\n===== HMAC VERIFICATION =====")

                if is_valid:
                    print("HMAC is valid. Message is authenticated.")
                else:
                    print("HMAC is invalid. Verification failed.")

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break

        else:
            print("Invalid choice. Try again.")


# ==========================================
# MAIN MENU
# ==========================================

def main():
    while True:
        print("\n===================================")
        print(" CRYPTOGRAPHIC DEMONSTRATION APP")
        print("===================================")

        print("1. Caesar Cipher")
        print("2. Monoalphabetic Cipher")
        print("3. Playfair Cipher")
        print("4. Rail Fence Cipher")
        print("5. DES Cipher")
        print("6. AES-128-GCM Cipher")
        print("7. RSA Cipher")
        print("8. Hybrid Encryption")
        print("9. SHA-256 Hashing")
        print("10. HMAC-SHA256")
        print("0. Exit")

        choice = input("\nChoose an algorithm: ")

        if choice == "1":
            caesar_menu()

        elif choice == "2":
            monoalphabetic_menu()

        elif choice == "3":
            playfair_menu()

        elif choice == "4":
            transposition_menu()

        elif choice == "5":
            des_menu()

        elif choice == "6":
            aes_gcm_menu()

        elif choice == "7":
            rsa_menu()

        elif choice == "8":
            hybrid_menu()

        elif choice == "9":
            sha256_menu()

        elif choice == "10":
            hmac_menu()

        elif choice == "0":
            print("\nThank you for using the application!")
            break

        else:
            print("\nInvalid choice. Please try again.")


# ==========================================
# PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()
