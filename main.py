import time

from classical.caesar import decrypt_caesar, encrypt_caesar
from classical.monoalphabetic import decrypt_monoalphabetic, encrypt_monoalphabetic
from classical.playfair import decrypt_playfair, encrypt_playfair
from classical.transposition import decrypt_rail_fence, encrypt_rail_fence
from classical.vigenere import decrypt_vigenere, encrypt_vigenere
from modern.aes_gcm import decrypt_aes_gcm, encrypt_aes_gcm, generate_aes_key
from modern.des import decrypt_des, encrypt_des
from modern.hmac_sha256 import generate_hmac, verify_hmac
from modern.hotp import generate_hotp, verify_hotp
from modern.hybrid import decrypt_hybrid, encrypt_hybrid
from modern.otp import generate_otp, verify_otp
from modern.rsa import decrypt_rsa, encrypt_rsa, generate_rsa_keys
from modern.sha256 import hash_message
from modern.totp import generate_totp, verify_totp


def _run_menu(title, options):
    """Show a numbered submenu until the user chooses 0 (back).

    options is a list of (label, handler) pairs; handlers take no arguments
    and keep any state they need in closures.
    """
    while True:
        print(f"\n===== {title} =====")
        for number, (label, _handler) in enumerate(options, start=1):
            print(f"{number}. {label}")
        print("0. Back to Main Menu")
        choice = input("Choose an option: ")
        handlers = {str(n): handler for n, (_label, handler) in enumerate(options, 1)}
        if choice == "0":
            return
        if choice in handlers:
            handlers[choice]()
        else:
            print("Invalid choice. Try again.")


def _cipher_menu(title, encrypt, decrypt, key_prompt, convert_key=str):
    """Menu shared by the encrypt/decrypt ciphers with a typed key."""

    def make_handler(function, message_prompt, result_label):
        def handler():
            message = input(message_prompt)
            try:
                key = convert_key(input(key_prompt))
                print(result_label, function(message, key))
            except (ValueError, TypeError) as error:
                print("Error:", error)

        return handler

    _run_menu(title, [
        ("Encrypt", make_handler(encrypt, "Enter your message: ", "Encrypted Message:")),
        ("Decrypt", make_handler(decrypt, "Enter encrypted message: ", "Decrypted Message:")),
    ])


def caesar_menu():
    _cipher_menu("CAESAR CIPHER", encrypt_caesar, decrypt_caesar,
                 "Enter shift value: ", int)


def monoalphabetic_menu():
    _cipher_menu("MONOALPHABETIC CIPHER", encrypt_monoalphabetic,
                 decrypt_monoalphabetic, "Enter 26-character key: ")


def playfair_menu():
    _cipher_menu("PLAYFAIR CIPHER", encrypt_playfair, decrypt_playfair,
                 "Enter keyword: ")


def vigenere_menu():
    _cipher_menu("VIGENÈRE CIPHER", encrypt_vigenere, decrypt_vigenere,
                 "Enter keyword: ")


def transposition_menu():
    _cipher_menu("RAIL FENCE CIPHER", encrypt_rail_fence, decrypt_rail_fence,
                 "Enter number of rails: ", int)


def des_menu():
    _cipher_menu("DES ENCRYPTION", encrypt_des, decrypt_des,
                 "Enter 8-character key: ")


def aes_gcm_menu():
    def encrypt():
        message = input("Enter your message: ")
        key = generate_aes_key()
        nonce, ciphertext = encrypt_aes_gcm(message, key)
        print("\n===== AES-GCM RESULT =====")
        print("AES Key (HEX):", key.hex().upper())
        print("Nonce (HEX):", nonce)
        print("Ciphertext (HEX):", ciphertext)

    def decrypt():
        key_hex = input("Enter AES Key (HEX): ")
        nonce = input("Enter Nonce (HEX): ")
        ciphertext = input("Enter Ciphertext (HEX): ")
        try:
            plaintext = decrypt_aes_gcm(nonce, ciphertext, bytes.fromhex(key_hex))
            print("Decrypted Message:", plaintext)
        except (ValueError, TypeError) as error:
            print("Decryption failed:", error)

    _run_menu("AES-GCM ENCRYPTION", [("Encrypt", encrypt), ("Decrypt", decrypt)])


def rsa_menu():
    print("\nGenerating RSA-2048 key pair...")
    try:
        private_key, public_key = generate_rsa_keys()

        def encrypt():
            message = input("Enter your message: ")
            try:
                print("\nEncrypted Message (HEX):", encrypt_rsa(message, public_key))
            except (ValueError, TypeError) as error:
                print("Encryption failed:", error)

        def decrypt():
            ciphertext = input("Enter ciphertext (HEX): ")
            try:
                print("Decrypted Message:", decrypt_rsa(ciphertext, private_key))
            except (ValueError, TypeError) as error:
                print("Decryption failed:", error)

        def regenerate():
            nonlocal private_key, public_key
            private_key, public_key = generate_rsa_keys()
            print("New RSA-2048 key pair generated for this session.")

        _run_menu("RSA ENCRYPTION", [
            ("Encrypt", encrypt),
            ("Decrypt", decrypt),
            ("Regenerate RSA Key Pair (Test Wrong Private Key)", regenerate),
        ])
    except Exception as error:
        print("RSA error:", error)


def hybrid_menu():
    print("\nGenerating RSA-2048 key pair...")
    try:
        private_key, public_key = generate_rsa_keys()
    except Exception as error:
        print("RSA key generation failed:", error)
        return
    encrypted_data = None

    def encrypt():
        nonlocal encrypted_data
        message = input("Enter your message: ")
        try:
            encrypted_data = encrypt_hybrid(message, public_key)
            print("\n===== HYBRID ENCRYPTION RESULT =====")
            print("Encrypted AES Key (HEX):", encrypted_data["encrypted_aes_key"])
            print("Nonce (HEX):", encrypted_data["nonce"])
            print("Ciphertext (HEX):", encrypted_data["ciphertext"])
        except (ValueError, TypeError) as error:
            print("Encryption failed:", error)

    def decrypt():
        if encrypted_data is None:
            print("Please encrypt a message first.")
            return
        try:
            plaintext = decrypt_hybrid(
                encrypted_data["encrypted_aes_key"], encrypted_data["nonce"],
                encrypted_data["ciphertext"], private_key,
            )
            print("\nDecrypted Message:", plaintext)
        except (ValueError, TypeError) as error:
            print("Decryption failed:", error)

    def regenerate():
        nonlocal private_key, public_key
        try:
            private_key, public_key = generate_rsa_keys()
            print("New RSA-2048 key pair generated. Previously encrypted data is kept to test wrong-key failure.")
        except Exception as error:
            print("RSA key generation failed:", error)

    _run_menu("HYBRID ENCRYPTION", [
        ("Encrypt", encrypt),
        ("Decrypt", decrypt),
        ("Regenerate RSA Key Pair (Test Wrong Private Key)", regenerate),
    ])


def sha256_menu():
    def generate():
        message = input("Enter your message: ")
        try:
            result = hash_message(message)
            print("\n===== SHA-256 RESULT =====")
            print("Original Message:", message)
            print("SHA-256 Hash:", result)
        except (ValueError, TypeError) as error:
            print("Error:", error)

    _run_menu("SHA-256 HASHING", [("Generate SHA-256 Hash", generate)])


def hmac_menu():
    def generate():
        message = input("Enter your message: ")
        key = input("Enter secret key: ")
        try:
            result = generate_hmac(message, key.encode("utf-8"))
            print("\n===== HMAC RESULT =====")
            print("Original Message:", message)
            print("HMAC-SHA256:", result)
        except (ValueError, TypeError) as error:
            print("Error:", error)

    def verify():
        message = input("Enter your message: ")
        key = input("Enter secret key: ")
        received_hmac = input("Enter received HMAC: ")
        try:
            if verify_hmac(message, key.encode("utf-8"), received_hmac):
                print("HMAC Verification Successful!")
            else:
                print("HMAC Verification Failed!")
        except (ValueError, TypeError) as error:
            print("Error:", error)

    _run_menu("HMAC-SHA256", [("Generate HMAC", generate), ("Verify HMAC", verify)])


def otp_menu():
    generated_otp = None

    def generate():
        nonlocal generated_otp
        length = input("Enter OTP length (4-10): ")
        try:
            generated_otp = generate_otp(int(length))
            print("\n===== OTP RESULT =====")
            print("Generated OTP:", generated_otp)
        except (ValueError, TypeError) as error:
            print("Error:", error)

    def verify():
        nonlocal generated_otp
        if generated_otp is None:
            print("Please generate an OTP first.")
            return
        input_otp = input("Enter OTP to verify: ")
        try:
            if verify_otp(input_otp, generated_otp):
                print("OTP verification successful!")
                generated_otp = None
            else:
                print("Invalid OTP!")
        except (ValueError, TypeError) as error:
            print("Error:", error)

    _run_menu("ONE-TIME PASSWORD (OTP)",
              [("Generate OTP", generate), ("Verify OTP", verify)])


def hotp_menu():
    secret = input("Enter secret key: ").encode("utf-8")
    counter = 0
    generated_otp = None

    def generate():
        nonlocal generated_otp
        try:
            generated_otp = generate_hotp(secret, counter)
            print("\n===== HOTP RESULT =====")
            print("Counter:", counter)
            print("Generated HOTP:", generated_otp)
        except (ValueError, TypeError) as error:
            print("Error:", error)

    def verify():
        nonlocal counter, generated_otp
        if generated_otp is None:
            print("Please generate HOTP first.")
            return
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

    _run_menu("HOTP AUTHENTICATION",
              [("Generate HOTP", generate), ("Verify HOTP", verify)])


def totp_menu():
    secret = input("Enter secret key: ").encode("utf-8")

    def generate():
        try:
            generated_otp = generate_totp(secret)
            print("\n===== TOTP RESULT =====")
            print("Generated TOTP:", generated_otp)
            print("Time interval: 30 seconds")
        except (ValueError, TypeError) as error:
            print("Error:", error)

    def verify(expired=False):
        entered_otp = input("Enter TOTP: ")
        try:
            timestamp = int(time.time()) + 120 if expired else None
            valid = verify_totp(entered_otp, secret, interval=30, digits=6,
                                window=1, timestamp=timestamp)
            if valid:
                print("TOTP Verification Successful!")
            elif expired:
                print("Expired / out-of-window TOTP rejected (+120s)!")
            else:
                print("Invalid or expired TOTP!")
        except (ValueError, TypeError) as error:
            print("Error:", error)

    _run_menu("TOTP AUTHENTICATION", [
        ("Generate TOTP", generate),
        ("Verify TOTP", lambda: verify()),
        ("Verify Expired TOTP (Simulate +120s Out-of-Window)",
         lambda: verify(expired=True)),
    ])


MENUS = [
    ("Caesar Cipher", caesar_menu),
    ("Monoalphabetic Cipher", monoalphabetic_menu),
    ("Playfair Cipher", playfair_menu),
    ("Vigenère Cipher", vigenere_menu),
    ("Transposition Cipher", transposition_menu),
    ("DES Encryption", des_menu),
    ("AES-GCM Encryption", aes_gcm_menu),
    ("RSA Encryption", rsa_menu),
    ("Hybrid Encryption", hybrid_menu),
    ("SHA-256 Hashing", sha256_menu),
    ("HMAC-SHA256", hmac_menu),
    ("One-Time Password (OTP)", otp_menu),
    ("HOTP Authentication", hotp_menu),
    ("TOTP Authentication", totp_menu),
]


def main():
    while True:
        print("\n======================================")
        print("   CRYPTOGRAPHIC DEMONSTRATION APP")
        print("======================================")
        for number, (label, _menu) in enumerate(MENUS, start=1):
            print(f"{number}. {label}")
        print("0. Exit")
        choice = input("\nChoose an option: ")
        if choice == "0":
            print("\nThank you for using the application!")
            break
        menus = {str(n): menu for n, (_label, menu) in enumerate(MENUS, 1)}
        if choice in menus:
            menus[choice]()
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
