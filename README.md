<div align="center">

# 🔐 Cryptographic Demonstration Application

**Thirteen cryptographic algorithms, one desktop app — built to be seen, run, and broken on purpose.**

A hands-on tour of classical ciphers, modern symmetric and asymmetric encryption,
hybrid encryption, hashing, and one-time-password authentication, with both a
graphical interface and an interactive terminal menu.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-CustomTkinter-1F6AA5?style=for-the-badge)
![Crypto](https://img.shields.io/badge/Crypto-cryptography-7C3AED?style=for-the-badge)
![Tests](https://img.shields.io/badge/Tests-103%20unit%20tests-16A34A?style=for-the-badge)

*Security of Information Systems course project*

</div>

---

## Table of Contents

- [Overview](#overview)
- [Implemented Algorithms](#implemented-algorithms)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Using the GUI](#using-the-gui)
- [Using the Terminal Interface](#using-the-terminal-interface)
- [Failure Cases to Demonstrate](#failure-cases-to-demonstrate)
- [Running the Tests](#running-the-tests)
- [Security Notes](#security-notes)

---

## Overview

This application demonstrates how cryptographic algorithms actually behave —
not just how they encrypt, but how they **fail** when a key is wrong, a
ciphertext is modified, or a code expires. Every algorithm can be exercised
interactively, and the failure cases are first-class features, not afterthoughts.

Two interfaces share the same algorithm modules:

| Interface | Entry point | Best for |
|---|---|---|
| 🖥️ Desktop GUI (CustomTkinter, dark theme) | `python gui.py` | Presentations and visual demos |
| ⌨️ Interactive terminal menu | `python main.py` | Quick experiments, no display needed |

---

## Implemented Algorithms

### Classical Ciphers

| Algorithm | Key | Notes |
|---|---|---|
| Caesar | Integer shift | Alphabet rotation; case and punctuation preserved |
| Monoalphabetic Substitution | 26-letter permutation | Validated to contain A–Z exactly once |
| Playfair | Keyword | 5×5 matrix, J merged into I, non-letters stripped, filler X (Q after X) for double letters |
| Rail Fence (Transposition) | Number of rails (≥ 2) | Zigzag writing, read row by row |

### Modern Symmetric Encryption

| Algorithm | Key | Mode / Padding | Implementation |
|---|---|---|---|
| DES | Exactly 8 bytes (UTF-8) | CBC, PKCS#7-style padding, random IV | **Hand-written** 16-round Feistel network with full IP/FP/E/P/PC-1/PC-2 tables and S-boxes |
| AES-128 | 16 bytes (generated) | GCM, 96-bit random nonce | `cryptography` library (AEAD — encryption + authentication tag) |

### Asymmetric & Hybrid Encryption

| Scheme | Details |
|---|---|
| RSA | 2048-bit by default (configurable: at least 2048, multiple of 256); OAEP padding with SHA-256 (MGF1-SHA256); direct encryption limited to 190 bytes at 2048 bits |
| Hybrid | Random AES-128-GCM key encrypts the message; RSA-2048 OAEP encrypts the AES key — the pattern real systems use for long messages |

### Hashing & Message Authentication

| Algorithm | Details |
|---|---|
| SHA-256 | One-way digest, uppercase hex output |
| HMAC-SHA256 | Keyed authentication code; verification uses constant-time comparison |

### One-Time Passwords

| Scheme | Standard | Details |
|---|---|---|
| OTP | — | Random numeric code, 4–10 digits (`secrets` module), constant-time verification |
| HOTP | RFC 4226 | Counter-based, 6–8 digits; counter advances after each successful verification |
| TOTP | RFC 6238 | Time-based, 30-second step, ±1 window tolerance, expired-code simulation (+120 s) |

---

## Architecture

Both interfaces are shells over the same algorithm packages — the
cryptography itself lives in `classical/` and `modern/`, not in the UI layer.

```mermaid
flowchart TD
    GUI["🖥️ gui.py<br/>CustomTkinter · 6 pages"] --> CORE
    CLI["⌨️ main.py<br/>Terminal menu · 13 options"] --> CORE
    subgraph CORE["Algorithm modules"]
        C["classical/<br/>Caesar · Monoalphabetic<br/>Playfair · Rail Fence"]
        M["modern/<br/>DES · AES-GCM · RSA · Hybrid<br/>SHA-256 · HMAC · OTP · HOTP · TOTP"]
    end
    M --> LIB["cryptography library<br/>AES-GCM · RSA-OAEP"]
    TESTS["🧪 tests/<br/>unittest suite"] --> CORE
```

Design conventions used throughout:

- **Consistent API** — every module exposes plain functions
  (`encrypt_*` / `decrypt_*`, `generate_*` / `verify_*`); ciphertexts, nonces,
  and digests are returned as uppercase hex strings.
- **Strict input validation** — wrong types, key lengths, and malformed hex
  raise clear `TypeError` / `ValueError` messages that both interfaces display.
- **Secure randomness** — AES keys from the `cryptography` library, nonces
  from `os.urandom`, the DES IV and OTP digits from the `secrets` module.
- **Constant-time comparison** — HMAC and OTP verification use
  `hmac.compare_digest` / `secrets.compare_digest`.

---

## Project Structure

```text
Cryptographic-Demonstration-Application/
├── gui.py                  # Desktop GUI (CustomTkinter)
├── main.py                 # Interactive terminal menu
├── requirements.txt
├── classical/
│   ├── caesar.py           # Caesar cipher
│   ├── monoalphabetic.py   # Monoalphabetic substitution
│   ├── playfair.py         # Playfair cipher
│   └── transposition.py    # Rail fence transposition
├── modern/
│   ├── des.py              # Hand-written DES (CBC)
│   ├── aes_gcm.py          # AES-128-GCM
│   ├── rsa.py              # RSA-2048 OAEP-SHA256
│   ├── hybrid.py           # Hybrid AES-GCM + RSA
│   ├── sha256.py           # SHA-256 hashing
│   ├── hmac_sha256.py      # HMAC-SHA256
│   ├── otp.py              # Random OTP
│   ├── hotp.py             # HOTP (RFC 4226)
│   └── totp.py             # TOTP (RFC 6238)
└── tests/                  # unittest suite, one file per algorithm
```

---

## Getting Started

**Requirements:** Python 3.10 or newer.

```bash
git clone https://github.com/AhmedHatem2244/Cryptographic-Demonstration-Application.git
cd Cryptographic-Demonstration-Application
pip install -r requirements.txt
```

Dependencies are just two: [`cryptography`](https://cryptography.io)
(AES-GCM, RSA) and [`customtkinter`](https://customtkinter.tomschimansky.com)
(GUI). The terminal interface needs only `cryptography`.

---

## Using the GUI

```bash
python gui.py
```

A dark-themed window (1250×820, "Crypto Guard") with a sidebar and six pages:

| Page | What you can do |
|---|---|
| **Dashboard** | "Welcome to Crypto Guard" — cards linking to the five modules below |
| **Classical Ciphers** | Caesar, Monoalphabetic, Playfair, Rail Fence — encrypt/decrypt |
| **Modern Encryption** | DES, AES-GCM, RSA-OAEP — with in-session RSA key generation |
| **Hybrid Encryption** | Generate keys, encrypt, then decrypt the data kept in memory |
| **Hashing & HMAC** | SHA-256 digests; generate and verify HMACs |
| **Authentication** | OTP / HOTP / TOTP generation and verification, including a "Verify Expired (+120s)" simulation |

---

## Using the Terminal Interface

```bash
python main.py
```

A numbered menu with one submenu per algorithm (13 in total). Each submenu
loops until you choose `0` to go back, so you can encrypt, copy the output,
decrypt it, then deliberately break it — all in one session.

---

## Failure Cases to Demonstrate

The interesting part. Each of these is designed to fail loudly and clearly:

| Scenario | How | Expected result |
|---|---|---|
| AES-GCM wrong key | Decrypt with a modified key | Authentication fails — decryption rejected |
| AES-GCM tampered ciphertext | Flip one hex character | Authentication tag mismatch — rejected |
| RSA wrong private key | Regenerate the key pair (menu option 3), then decrypt old ciphertext | Decryption fails |
| Hybrid wrong private key | Same trick on the Hybrid page/menu | AES key cannot be recovered — fails |
| HMAC modified message/key | Verify against a changed message or key | Verification fails |
| Invalid OTP | Enter a wrong code | Rejected; HOTP counter does not advance |
| Expired TOTP | "Verify Expired (+120s)" in the GUI, option 3 in the CLI | Out-of-window code rejected |

---

## Running the Tests

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

**103 unit tests** across 13 test modules — one per algorithm — covering round-trips
(encrypt → decrypt returns the original), known behaviour, and the failure
cases above.

---

## Security Notes

> ⚠️ **Educational project.** The classical ciphers and DES are implemented
> for demonstration and are **not secure** for real data — DES's 56-bit key
> is brute-forceable, and classical ciphers fall to basic cryptanalysis.
> AES-GCM, RSA-OAEP, HMAC-SHA256, and the OTP schemes use sound parameters
> via the `cryptography` library and the standard library, but this codebase
> as a whole has not been audited and should not protect production secrets.

---

<div align="center">

Built for the **Security of Information Systems** course ·
Classical ciphers by hand, modern crypto done properly, failures included.

</div>
