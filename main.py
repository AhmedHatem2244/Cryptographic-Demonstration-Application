
import time

from classical.caesar import encrypt_caesar, decrypt_caesar
from classical.monoalphabetic import (
    encrypt_monoalphabetic,
    decrypt_monoalphabetic
)
from classical.playfair import encrypt_playfair, decrypt_playfair
from classical.transposition import encrypt_rail_fence, decrypt_rail_fence

from modern.des import encrypt_des, decrypt_des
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
from modern.hybrid import encrypt_hybrid, decrypt_hybrid

from modern.sha256 import hash_message
from modern.hmac_sha256 import generate_hmac, verify_hmac
from modern.otp import generate_otp, verify_otp
from modern.hotp import generate_hotp, verify_hotp
from modern.totp import generate_totp, verify_totp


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
            try:
                shift = int(input("Enter shift value: "))
                result = encrypt_caesar(message, shift)
                print("Encrypted Message:", result)
            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            message = input("Enter encrypted message: ")
            try:
                shift = int(input("Enter shift value: "))
                result = decrypt_caesar(message, shift)
                print("Decrypted Message:", result)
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
            key = input("Enter 26-character key: ")

            try:
                result = encrypt_monoalphabetic(message, key)
                print("Encrypted Message:", result)
            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            message = input("Enter encrypted message: ")
            key = input("Enter 26-character key: ")

            try:
                result = decrypt_monoalphabetic(message, key)
                print("Decrypted Message:", result)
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
                print("Encrypted Message:", result)
            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            message = input("Enter encrypted message: ")
            key = input("Enter keyword: ")

            try:
                result = decrypt_playfair(message, key)
                print("Decrypted Message:", result)
            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")


# ==========================================
# TRANSPOSITION CIPHER MENU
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
            try:
                rails = int(input("Enter number of rails: "))
                result = encrypt_rail_fence(message, rails)
                print("Encrypted Message:", result)
            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            message = input("Enter encrypted message: ")
            try:
                rails = int(input("Enter number of rails: "))
                result = decrypt_rail_fence(message, rails)
                print("Decrypted Message:", result)
            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")


# ==========================================
# DES MENU
# ==========================================

def des_menu():
    while True:
        print("\n===== DES ENCRYPTION =====")
        print("1. Encrypt")
        print("2. Decrypt")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter your message: ")
            key = input("Enter 8-character key: ")

            try:
                result = encrypt_des(message, key)
                print("Encrypted Message:", result)
            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            message = input("Enter encrypted message: ")
            key = input("Enter 8-character key: ")

            try:
                result = decrypt_des(message, key)
                print("Decrypted Message:", result)
            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")


# ==========================================
# AES-GCM MENU
# ==========================================

def aes_gcm_menu():
    while True:
        print("\n===== AES-GCM ENCRYPTION =====")
        print("1. Encrypt")
        print("2. Decrypt")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter your message: ")

            key = generate_aes_key()
            nonce, ciphertext = encrypt_aes_gcm(message, key)

            print("\n===== AES-GCM RESULT =====")
            print("AES Key (HEX):", key.hex().upper())
            print("Nonce (HEX):", nonce)
            print("Ciphertext (HEX):", ciphertext)

        elif choice == "2":
            key_hex = input("Enter AES Key (HEX): ")
            nonce = input("Enter Nonce (HEX): ")
            ciphertext = input("Enter Ciphertext (HEX): ")

            try:
                key = bytes.fromhex(key_hex)
                plaintext = decrypt_aes_gcm(
                    nonce,
                    ciphertext,
                    key
                )

                print("Decrypted Message:", plaintext)

            except (ValueError, TypeError) as error:
                print("Decryption failed:", error)

        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")


# ==========================================
# RSA MENU
# ==========================================

def rsa_menu():
    print("\nGenerating RSA-2048 key pair...")

    try:
        private_key, public_key = generate_rsa_keys()

        while True:
            print("\n===== RSA ENCRYPTION =====")
            print("1. Encrypt")
            print("2. Decrypt")
            print("3. Regenerate RSA Key Pair (Test Wrong Private Key)")
            print("0. Back to Main Menu")

            choice = input("Choose an option: ")

            if choice == "1":
                message = input("Enter your message: ")

                try:
                    ciphertext = encrypt_rsa(message, public_key)
                    print("\nEncrypted Message (HEX):", ciphertext)

                except (ValueError, TypeError) as error:
                    print("Encryption failed:", error)

            elif choice == "2":
                ciphertext = input("Enter ciphertext (HEX): ")

                try:
                    plaintext = decrypt_rsa(ciphertext, private_key)
                    print("Decrypted Message:", plaintext)

                except (ValueError, TypeError) as error:
                    print("Decryption failed:", error)

            elif choice == "3":
                private_key, public_key = generate_rsa_keys()
                print("New RSA-2048 key pair generated for this session.")

            elif choice == "0":
                break
            else:
                print("Invalid choice. Try again.")

    except Exception as error:
        print("RSA error:", error)


# ==========================================
# HYBRID ENCRYPTION MENU
# ==========================================

def hybrid_menu():
    print("\nGenerating RSA-2048 key pair...")

    try:
        private_key, public_key = generate_rsa_keys()
    except Exception as error:
        print("RSA key generation failed:", error)
        return

    encrypted_data = None

    while True:
        print("\n===== HYBRID ENCRYPTION =====")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Regenerate RSA Key Pair (Test Wrong Private Key)")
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
                print(
                    "Encrypted AES Key (HEX):",
                    encrypted_data["encrypted_aes_key"]
                )
                print("Nonce (HEX):", encrypted_data["nonce"])
                print("Ciphertext (HEX):", encrypted_data["ciphertext"])

            except (ValueError, TypeError) as error:
                print("Encryption failed:", error)

        elif choice == "2":
            if encrypted_data is None:
                print("Please encrypt a message first.")
                continue

            try:
                plaintext = decrypt_hybrid(
                    encrypted_data["encrypted_aes_key"],
                    encrypted_data["nonce"],
                    encrypted_data["ciphertext"],
                    private_key
                )

                print("\nDecrypted Message:", plaintext)

            except (ValueError, TypeError) as error:
                print("Decryption failed:", error)

        elif choice == "3":
            try:
                private_key, public_key = generate_rsa_keys()
                print("New RSA-2048 key pair generated. Previously encrypted data is kept to test wrong-key failure.")
            except Exception as error:
                print("RSA key generation failed:", error)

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
            key = input("Enter secret key: ")

            try:
                result = generate_hmac(
                    message,
                    key.encode("utf-8")
                )

                print("\n===== HMAC RESULT =====")
                print("Original Message:", message)
                print("HMAC-SHA256:", result)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            message = input("Enter your message: ")
            key = input("Enter secret key: ")
            received_hmac = input("Enter received HMAC: ")

            try:
                result = verify_hmac(
                    message,
                    key.encode("utf-8"),
                    received_hmac
                )

                if result:
                    print("HMAC Verification Successful!")
                else:
                    print("HMAC Verification Failed!")

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")


# ==========================================
# OTP MENU
# ==========================================

def otp_menu():
    generated_otp = None

    while True:
        print("\n===== ONE-TIME PASSWORD (OTP) =====")
        print("1. Generate OTP")
        print("2. Verify OTP")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            length = input("Enter OTP length (4-10): ")

            try:
                length = int(length)
                generated_otp = generate_otp(length)

                print("\n===== OTP RESULT =====")
                print("Generated OTP:", generated_otp)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            if generated_otp is None:
                print("Please generate an OTP first.")
                continue

            input_otp = input("Enter OTP to verify: ")

            try:
                result = verify_otp(input_otp, generated_otp)

                if result:
                    print("OTP verification successful!")
                    generated_otp = None
                else:
                    print("Invalid OTP!")

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")


# ==========================================
# HOTP MENU
# ==========================================

def hotp_menu():
    secret = input("Enter secret key: ").encode("utf-8")
    counter = 0
    generated_otp = None

    while True:
        print("\n===== HOTP AUTHENTICATION =====")
        print("1. Generate HOTP")
        print("2. Verify HOTP")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            try:
                generated_otp = generate_hotp(secret, counter)

                print("\n===== HOTP RESULT =====")
                print("Counter:", counter)
                print("Generated HOTP:", generated_otp)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            if generated_otp is None:
                print("Please generate HOTP first.")
                continue

            entered_otp = input("Enter HOTP: ")

            try:
                if verify_hotp(entered_otp, secret, counter):
                    print("HOTP Verification Successful!")
                    counter += 1
                    generated_otp = None
                else:
                    print("Invalid HOTP!")

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")


# ==========================================
# TOTP MENU
# ==========================================

def totp_menu():
    secret = input("Enter secret key: ").encode("utf-8")

    while True:
        print("\n===== TOTP AUTHENTICATION =====")
        print("1. Generate TOTP")
        print("2. Verify TOTP")
        print("3. Verify Expired TOTP (Simulate +120s Out-of-Window)")
        print("0. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            try:
                generated_otp = generate_totp(secret)

                print("\n===== TOTP RESULT =====")
                print("Generated TOTP:", generated_otp)
                print("Time interval: 30 seconds")

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "2":
            entered_otp = input("Enter TOTP: ")

            try:
                if verify_totp(
                    entered_otp,
                    secret,
                    interval=30,
                    digits=6,
                    window=1
                ):
                    print("TOTP Verification Successful!")
                else:
                    print("Invalid or expired TOTP!")

            except (ValueError, TypeError) as error:
                print("Error:", error)

        elif choice == "3":
            entered_otp = input("Enter TOTP: ")

            try:
                if verify_totp(
                    entered_otp,
                    secret,
                    interval=30,
                    digits=6,
                    window=1,
                    timestamp=int(time.time()) + 120
                ):
                    print("TOTP Verification Successful!")
                else:
                    print("Expired / out-of-window TOTP rejected (+120s)!")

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
        print("\n======================================")
        print("   CRYPTOGRAPHIC DEMONSTRATION APP")
        print("======================================")

        print("1. Caesar Cipher")
        print("2. Monoalphabetic Cipher")
        print("3. Playfair Cipher")
        print("4. Transposition Cipher")
        print("5. DES Encryption")
        print("6. AES-GCM Encryption")
        print("7. RSA Encryption")
        print("8. Hybrid Encryption")
        print("9. SHA-256 Hashing")
        print("10. HMAC-SHA256")
        print("11. One-Time Password (OTP)")
        print("12. HOTP Authentication")
        print("13. TOTP Authentication")
        print("0. Exit")

        choice = input("\nChoose an option: ")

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
        elif choice == "11":
            otp_menu()
        elif choice == "12":
            hotp_menu()
        elif choice == "13":
            totp_menu()
        elif choice == "0":
            print("\nThank you for using the application!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
