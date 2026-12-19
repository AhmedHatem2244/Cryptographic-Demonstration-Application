# Cryptographic Demonstration Application

A standalone Python application for the **Security of Information Systems** course project, providing both a desktop GUI (`customtkinter`) and an interactive terminal interface to demonstrate classical ciphers, modern symmetric/asymmetric encryption, hybrid encryption, cryptographic hashing, HMAC, and one-time passwords (OTP, HOTP, TOTP).

> **Educational Disclaimer:** Classical ciphers (Caesar, Monoalphabetic, Playfair, Vigenère, Rail Fence) and DES are implemented strictly for educational demonstration and are not secure for real-world data protection. Use only test data—never enter or commit real keys, passwords, or secrets.

---

## Implemented Modules

| Stage | Category | Algorithms & Modules |
| :--- | :--- | :--- |
| **1 & 2** | **Classical Ciphers** (manual, no crypto libraries) | Caesar (`classical/caesar.py`), Monoalphabetic (`classical/monoalphabetic.py`), Playfair (`classical/playfair.py`), Vigenère (`classical/vigenere.py`), Rail Fence Transposition (`classical/transposition.py`) |
| **1 & 2** | **Symmetric Block Ciphers** | Manual 16-round Feistel DES in CBC mode (`modern/des.py`), AES-128-GCM via `cryptography` (`modern/aes_gcm.py`) |
| **3** | **Asymmetric & Hybrid Encryption** | RSA-2048 with OAEP + SHA-256 (`modern/rsa.py`), Hybrid AES-GCM + RSA-OAEP key wrapping (`modern/hybrid.py`) |
| **4** | **Hashing & Message Authentication** | SHA-256 (`modern/sha256.py`), HMAC-SHA256 with constant-time verification (`modern/hmac_sha256.py`) |
| **4** | **One-Time Passwords** | Random OTP (`modern/otp.py`), RFC 4226 HOTP (`modern/hotp.py`), RFC 6238 TOTP (`modern/totp.py`) |
| **5** | **Application & Testing** | Desktop GUI (`gui.py`), Interactive CLI (`main.py`), Unit Test Suite (`tests/`) |

---

## Setup & Installation

1. Ensure **Python 3.10+** is installed.
2. Install the required dependencies:

```powershell
python -m pip install -r requirements.txt
```

---

## Running the Application

### Option 1: Graphical User Interface (Recommended)

```powershell
python gui.py
```

### Option 2: Interactive Terminal Menu

```powershell
python main.py
```

---

## Demonstrating Required Failure Cases

- **AES-GCM (Wrong Key / Modified Ciphertext):** Encrypt a message, copy the generated Key, Nonce, and Ciphertext HEX, then change one hex character in the Key or Ciphertext before clicking **Decrypt** — authentication fails cleanly.
- **RSA-OAEP & Hybrid Encryption (Wrong Private Key):**
  - In **GUI**: Click **Generate RSA Keys** → **Encrypt** → click **Generate RSA Keys** again (replaces the session private key) → click **Decrypt**.
  - In **CLI**: Choose **1. Encrypt**, then **3. Regenerate RSA Key Pair**, then **2. Decrypt**.
- **HMAC-SHA256 (Modified Message / Key):** Generate an HMAC, modify a single character of the message or secret key, and run **Verify HMAC** — verification fails.
- **OTP / HOTP / TOTP (Invalid & Expired Codes):**
  - Enter a wrong code to verify invalid rejection.
  - For **TOTP**, click **Verify Expired (+120s)** in the GUI (or option **3** in the TOTP CLI menu) to demonstrate rejection of an out-of-window expired code.

---

## Running Unit Tests

Run all unit tests across classical and modern modules:

```powershell
python -m unittest discover -s tests -p "test_*.py" -v
```
