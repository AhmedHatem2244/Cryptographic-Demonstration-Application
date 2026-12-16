import time
import customtkinter as ctk
from tkinter import messagebox

# Classical algorithms
from classical.caesar import encrypt_caesar, decrypt_caesar
from classical.monoalphabetic import encrypt_monoalphabetic, decrypt_monoalphabetic
from classical.playfair import encrypt_playfair, decrypt_playfair
from classical.transposition import encrypt_rail_fence, decrypt_rail_fence

# Modern algorithms
from modern.des import encrypt_des, decrypt_des
from modern.aes_gcm import generate_aes_key, encrypt_aes_gcm, decrypt_aes_gcm
from modern.rsa import generate_rsa_keys, encrypt_rsa, decrypt_rsa
from modern.hybrid import encrypt_hybrid, decrypt_hybrid
from modern.sha256 import hash_message
from modern.hmac_sha256 import generate_hmac, verify_hmac
from modern.otp import generate_otp, verify_otp
from modern.hotp import generate_hotp, verify_hotp
from modern.totp import generate_totp, verify_totp


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class CryptoApp(ctk.CTk):
    BG = "#0B1120"
    SIDEBAR = "#111827"
    PANEL = "#172033"
    BLUE = "#38BDF8"
    MUTED = "#94A3B8"

    def __init__(self):
        super().__init__()
        self.title("Cryptographic Demonstration Application")
        self.geometry("1250x820")
        self.minsize(1050, 700)
        self.configure(fg_color=self.BG)

        self.rsa_private_key = None
        self.rsa_public_key = None
        self.hybrid_data = None
        self.hybrid_private_key = None
        self.hybrid_public_key = None
        self.otp_value = None
        self.hotp_secret = None
        self.hotp_counter = 0
        self.hotp_value = None

        self._build_sidebar()
        self.content = ctk.CTkFrame(self, fg_color=self.BG, corner_radius=0)
        self.content.pack(side="right", fill="both", expand=True)
        self.show_page("dashboard")

    # ---------- Shared UI helpers ----------

    def _build_sidebar(self):
        side = ctk.CTkFrame(self, width=235, fg_color=self.SIDEBAR, corner_radius=0)
        side.pack(side="left", fill="y")
        side.pack_propagate(False)

        ctk.CTkLabel(
            side, text="🛡 CRYPTO GUARD",
            font=("Arial", 22, "bold"), text_color=self.BLUE
        ).pack(pady=(30, 5))

        ctk.CTkLabel(
            side, text="Cryptographic Application",
            font=("Arial", 11), text_color=self.MUTED
        ).pack(pady=(0, 25))

        items = [
            ("Dashboard", "dashboard"),
            ("Classical Ciphers", "classical"),
            ("Modern Encryption", "modern"),
            ("Hybrid Encryption", "hybrid"),
            ("Hashing & HMAC", "hashing"),
            ("Authentication", "auth"),
        ]
        for label, page in items:
            ctk.CTkButton(
                side, text=label, height=43, anchor="w",
                fg_color="transparent", hover_color="#1E293B",
                text_color="#CBD5E1", font=("Arial", 14),
                command=lambda p=page: self.show_page(p)
            ).pack(fill="x", padx=13, pady=4)

        ctk.CTkLabel(
            side, text="Security of Information Systems\nProject",
            font=("Arial", 11), text_color="#64748B"
        ).pack(side="bottom", pady=22)

    def _clear(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def _header(self, title, subtitle=""):
        ctk.CTkLabel(
            self.content, text=title, font=("Arial", 29, "bold"),
            text_color="white"
        ).pack(anchor="w", padx=32, pady=(25, 4))
        if subtitle:
            ctk.CTkLabel(
                self.content, text=subtitle, font=("Arial", 13),
                text_color=self.MUTED
            ).pack(anchor="w", padx=32, pady=(0, 16))

    def _panel(self):
        frame = ctk.CTkScrollableFrame(
            self.content, fg_color=self.PANEL, corner_radius=15
        )
        frame.pack(fill="both", expand=True, padx=32, pady=(8, 25))
        return frame

    def _label(self, parent, text):
        ctk.CTkLabel(
            parent, text=text, font=("Arial", 13, "bold"),
            text_color="#E2E8F0"
        ).pack(anchor="w", padx=22, pady=(12, 5))

    def _entry(self, parent, placeholder="", width=None):
        kwargs = {"placeholder_text": placeholder, "height": 39}
        if width:
            kwargs["width"] = width
        widget = ctk.CTkEntry(parent, **kwargs)
        widget.pack(fill="x", padx=22, pady=(0, 5))
        return widget

    def _textbox(self, parent, height=95, placeholder=""):
        widget = ctk.CTkTextbox(parent, height=height, corner_radius=9)
        widget.pack(fill="x", padx=22, pady=(0, 5))
        if placeholder:
            widget.insert("1.0", placeholder)
        return widget

    def _read(self, widget):
        return widget.get("1.0", "end-1c")

    def _output(self, parent, height=100):
        self._label(parent, "Result")
        box = ctk.CTkTextbox(parent, height=height, corner_radius=9)
        box.pack(fill="x", padx=22, pady=(0, 18))
        box.configure(state="disabled")
        return box

    def _set_output(self, box, text):
        box.configure(state="normal")
        box.delete("1.0", "end")
        box.insert("1.0", str(text))
        box.configure(state="disabled")

    def _run(self, box, function):
        try:
            result = function()
            self._set_output(box, result)
        except Exception as exc:
            self._set_output(box, f"Error: {exc}")

    def _button(self, parent, text, command, color=None, width=145):
        ctk.CTkButton(
            parent, text=text, height=40, width=width,
            command=command,
            fg_color=color or "#1D6FA5",
            hover_color="#245B80"
        ).pack(side="left", padx=(22, 0), pady=12)

    def show_page(self, page):
        self._clear()
        pages = {
            "dashboard": self.dashboard_page,
            "classical": self.classical_page,
            "modern": self.modern_page,
            "hybrid": self.hybrid_page,
            "hashing": self.hashing_page,
            "auth": self.auth_page,
        }
        pages[page]()

    # ---------- Dashboard ----------

    def dashboard_page(self):
        self._header(
            "Welcome to Crypto Guard",
            "Explore cryptographic algorithms and security tools."
        )
        panel = self._panel()
        ctk.CTkLabel(
            panel, text="Cryptographic Modules",
            font=("Arial", 21, "bold"), text_color="white"
        ).pack(anchor="w", padx=22, pady=(20, 12))

        cards = [
            ("🔐  Classical Ciphers", "Caesar, Monoalphabetic, Playfair, Rail Fence", "classical"),
            ("🛡  Modern Encryption", "DES, AES-GCM and RSA-OAEP", "modern"),
            ("🔄  Hybrid Encryption", "AES-GCM with RSA-OAEP key protection", "hybrid"),
            ("#️⃣  Hashing & HMAC", "SHA-256 and HMAC-SHA256", "hashing"),
            ("🔑  Authentication", "OTP, HOTP and TOTP", "auth"),
        ]
        grid = ctk.CTkFrame(panel, fg_color="transparent")
        grid.pack(fill="both", expand=True, padx=12)
        for i, (title, desc, page) in enumerate(cards):
            card = ctk.CTkFrame(grid, fg_color="#202D43", corner_radius=12)
            card.grid(row=i // 2, column=i % 2, padx=9, pady=9, sticky="nsew")
            ctk.CTkLabel(
                card, text=title, font=("Arial", 17, "bold"),
                text_color=self.BLUE
            ).pack(anchor="w", padx=17, pady=(17, 7))
            ctk.CTkLabel(
                card, text=desc, font=("Arial", 12),
                text_color=self.MUTED, wraplength=390, justify="left"
            ).pack(anchor="w", padx=17, pady=(0, 10))
            ctk.CTkButton(
                card, text="Open module", command=lambda p=page: self.show_page(p)
            ).pack(anchor="w", padx=17, pady=(0, 17))
        grid.grid_columnconfigure((0, 1), weight=1)

    # ---------- Classical ciphers ----------

    def classical_page(self):
        self._header("Classical Ciphers", "Choose an algorithm, enter its key, and encrypt or decrypt.")
        p = self._panel()

        self._label(p, "Algorithm")
        algorithm = ctk.CTkOptionMenu(
            p, values=["Caesar", "Monoalphabetic", "Playfair", "Rail Fence"],
            height=38
        )
        algorithm.pack(anchor="w", padx=22, pady=(0, 8))

        self._label(p, "Message")
        message = self._textbox(p, 100)

        self._label(p, "Key / Parameter")
        key = self._entry(p, "Caesar shift / 26-letter substitution key / Playfair keyword / Rail count")

        result = self._output(p, 115)

        def execute(mode):
            def work():
                text = self._read(message)
                selected = algorithm.get()
                raw_key = key.get().strip()
                if not text:
                    raise ValueError("Please enter a message.")

                if selected == "Caesar":
                    if not raw_key:
                        raise ValueError("Enter the shift value.")
                    k = int(raw_key)
                    return encrypt_caesar(text, k) if mode == "encrypt" else decrypt_caesar(text, k)

                if selected == "Monoalphabetic":
                    if not raw_key:
                        raise ValueError("Enter the 26-character key.")
                    return encrypt_monoalphabetic(text, raw_key) if mode == "encrypt" else decrypt_monoalphabetic(text, raw_key)

                if selected == "Playfair":
                    if not raw_key:
                        raise ValueError("Enter the Playfair keyword.")
                    return encrypt_playfair(text, raw_key) if mode == "encrypt" else decrypt_playfair(text, raw_key)

                if not raw_key:
                    raise ValueError("Enter the number of rails.")
                rails = int(raw_key)
                return encrypt_rail_fence(text, rails) if mode == "encrypt" else decrypt_rail_fence(text, rails)
            self._run(result, work)

        buttons = ctk.CTkFrame(p, fg_color="transparent")
        buttons.pack(anchor="w")
        self._button(buttons, "Encrypt", lambda: execute("encrypt"))
        self._button(buttons, "Decrypt", lambda: execute("decrypt"), "#334155")

        ctk.CTkLabel(
            p,
            text="Note: Use the same key and algorithm for decryption. Playfair applies its normal digraph preparation rules.",
            text_color=self.MUTED, font=("Arial", 11), wraplength=850
        ).pack(anchor="w", padx=22, pady=(0, 18))

    # ---------- Modern encryption ----------

    def modern_page(self):
        self._header("Modern Encryption", "DES, AES-GCM and RSA encryption demonstrations.")
        p = self._panel()

        self._label(p, "Algorithm")
        algorithm = ctk.CTkOptionMenu(
            p, values=["DES", "AES-GCM", "RSA-OAEP"], height=38
        )
        algorithm.pack(anchor="w", padx=22, pady=(0, 8))

        self._label(p, "Message / Ciphertext")
        message = self._textbox(p, 85)

        self._label(p, "Key")
        key = self._entry(p, "DES: 8-character key | AES: 32 hex characters | RSA decrypt: ciphertext HEX")

        self._label(p, "Nonce (AES-GCM only)")
        nonce = self._entry(p, "Paste nonce HEX for AES-GCM decryption")

        result = self._output(p, 145)

        # Each screen session gets its own RSA key pair.
        rsa_status = ctk.CTkLabel(p, text="RSA key pair: not generated", text_color=self.MUTED)
        rsa_status.pack(anchor="w", padx=22, pady=5)

        def generate_keys():
            try:
                self.rsa_private_key, self.rsa_public_key = generate_rsa_keys()
                rsa_status.configure(text="RSA-2048 key pair generated for this session.", text_color="#4ADE80")
            except Exception as exc:
                rsa_status.configure(text=f"RSA key generation failed: {exc}", text_color="#F87171")

        def execute(mode):
            def work():
                selected = algorithm.get()
                value = self._read(message)
                key_value = key.get().strip()

                if selected == "DES":
                    if not key_value:
                        raise ValueError("Enter the DES key.")
                    return encrypt_des(value, key_value) if mode == "encrypt" else decrypt_des(value, key_value)

                if selected == "AES-GCM":
                    if mode == "encrypt":
                        aes_key = generate_aes_key()
                        n, c = encrypt_aes_gcm(value, aes_key)
                        return (
                            "AES Key (HEX): " + aes_key.hex().upper()
                            + "\nNonce (HEX): " + n
                            + "\nCiphertext (HEX): " + c
                        )
                    if not key_value or not nonce.get().strip() or not value.strip():
                        raise ValueError("Enter ciphertext, AES key HEX, and nonce HEX.")
                    aes_key = bytes.fromhex(key_value)
                    return decrypt_aes_gcm(nonce.get().strip(), value.strip(), aes_key)

                if self.rsa_private_key is None or self.rsa_public_key is None:
                    raise ValueError("Generate an RSA key pair first.")
                if mode == "encrypt":
                    return encrypt_rsa(value, self.rsa_public_key)
                return decrypt_rsa(value.strip(), self.rsa_private_key)

            self._run(result, work)

        controls = ctk.CTkFrame(p, fg_color="transparent")
        controls.pack(anchor="w")
        self._button(controls, "Generate RSA Keys", generate_keys, "#475569")
        self._button(controls, "Encrypt", lambda: execute("encrypt"))
        self._button(controls, "Decrypt", lambda: execute("decrypt"), "#334155")

        ctk.CTkLabel(
            p,
            text="AES-GCM encryption generates a fresh key and nonce. Save both values with the ciphertext to decrypt later. RSA uses the key pair generated in this page during the current app session.",
            text_color=self.MUTED, font=("Arial", 11), wraplength=900, justify="left"
        ).pack(anchor="w", padx=22, pady=(4, 18))

    # ---------- Hybrid encryption ----------

    def hybrid_page(self):
        self._header("Hybrid Encryption", "AES-GCM encrypts the message; RSA-OAEP protects the AES key.")
        p = self._panel()

        status = ctk.CTkLabel(
            p, text="RSA key pair: not generated",
            text_color=self.MUTED
        )
        status.pack(anchor="w", padx=22, pady=(15, 5))

        def make_keys():
            try:
                self.hybrid_private_key, self.hybrid_public_key = generate_rsa_keys()
                status.configure(text="RSA key pair generated.", text_color="#4ADE80")
            except Exception as exc:
                status.configure(text=f"Key generation failed: {exc}", text_color="#F87171")

        self._label(p, "Message")
        message = self._textbox(p, 100)
        result = self._output(p, 180)

        def encrypt():
            def work():
                if self.hybrid_public_key is None:
                    raise ValueError("Generate RSA keys first.")
                self.hybrid_data = encrypt_hybrid(self._read(message), self.hybrid_public_key)
                return (
                    "Encrypted AES Key (HEX): " + self.hybrid_data["encrypted_aes_key"]
                    + "\nNonce (HEX): " + self.hybrid_data["nonce"]
                    + "\nCiphertext (HEX): " + self.hybrid_data["ciphertext"]
                )
            self._run(result, work)

        def decrypt():
            def work():
                if self.hybrid_private_key is None:
                    raise ValueError("Generate RSA keys first.")
                if self.hybrid_data is None:
                    raise ValueError("Encrypt a message first in this session.")
                return decrypt_hybrid(
                    self.hybrid_data["encrypted_aes_key"],
                    self.hybrid_data["nonce"],
                    self.hybrid_data["ciphertext"],
                    self.hybrid_private_key
                )
            self._run(result, work)

        buttons = ctk.CTkFrame(p, fg_color="transparent")
        buttons.pack(anchor="w")
        self._button(buttons, "Generate RSA Keys", make_keys, "#475569")
        self._button(buttons, "Encrypt", encrypt)
        self._button(buttons, "Decrypt", decrypt, "#334155")

        ctk.CTkLabel(
            p,
            text="The encrypted values are kept in memory while open. Tip: Click 'Generate RSA Keys' after encrypting, then click 'Decrypt' to test wrong-private-key failure.",
            text_color=self.MUTED, font=("Arial", 11), wraplength=850
        ).pack(anchor="w", padx=22, pady=(5, 18))

    # ---------- Hashing and HMAC ----------

    def hashing_page(self):
        self._header("Hashing & HMAC", "Generate SHA-256 hashes and create or verify HMAC-SHA256.")
        p = self._panel()

        self._label(p, "Operation")
        operation = ctk.CTkOptionMenu(
            p, values=["SHA-256 Hash", "Generate HMAC", "Verify HMAC"],
            height=38
        )
        operation.pack(anchor="w", padx=22, pady=(0, 8))

        self._label(p, "Message")
        message = self._textbox(p, 90)

        self._label(p, "Secret key (for HMAC)")
        secret = self._entry(p, "Enter secret key")

        self._label(p, "Received HMAC (for verification)")
        received = self._entry(p, "Paste received HMAC HEX")

        result = self._output(p, 110)

        def execute():
            def work():
                text = self._read(message)
                selected = operation.get()
                if selected == "SHA-256 Hash":
                    return hash_message(text)
                key_bytes = secret.get().encode("utf-8")
                if selected == "Generate HMAC":
                    return generate_hmac(text, key_bytes)
                valid = verify_hmac(text, key_bytes, received.get().strip())
                return "HMAC verification successful." if valid else "HMAC verification failed."
            self._run(result, work)

        self._button(p, "Run", execute)

    # ---------- OTP / HOTP / TOTP ----------

    def auth_page(self):
        self._header("Authentication", "Generate and verify OTP, HOTP and TOTP codes.")
        p = self._panel()

        self._label(p, "Authentication method")
        method = ctk.CTkOptionMenu(
            p, values=["OTP", "HOTP", "TOTP"], height=38
        )
        method.pack(anchor="w", padx=22, pady=(0, 8))

        self._label(p, "Secret key (HOTP / TOTP)")
        secret = self._entry(p, "Enter a shared secret")

        self._label(p, "OTP length (OTP only)")
        length = self._entry(p, "Default: 6")

        self._label(p, "OTP / code to verify")
        entered = self._entry(p, "Enter generated or received code")

        result = self._output(p, 125)

        def generate():
            def work():
                selected = method.get()
                if selected == "OTP":
                    digits = int(length.get().strip() or "6")
                    self.otp_value = generate_otp(digits)
                    return "Generated OTP: " + self.otp_value

                secret_bytes = secret.get().encode("utf-8")
                if not secret_bytes:
                    raise ValueError("Enter a non-empty secret key.")

                if selected == "HOTP":
                    self.hotp_secret = secret_bytes
                    self.hotp_value = generate_hotp(self.hotp_secret, self.hotp_counter)
                    return (
                        f"Counter: {self.hotp_counter}\n"
                        f"Generated HOTP: {self.hotp_value}"
                    )

                self.totp_secret = secret_bytes
                self.totp_value = generate_totp(self.totp_secret)
                return "Generated TOTP: " + self.totp_value + "\nThis code changes with time."
            self._run(result, work)

        def verify():
            def work():
                selected = method.get()
                code = entered.get().strip()
                if not code:
                    raise ValueError("Enter the code to verify.")

                if selected == "OTP":
                    if self.otp_value is None:
                        raise ValueError("Generate an OTP first.")
                    valid = verify_otp(code, self.otp_value)
                    if valid:
                        self.otp_value = None
                    return "OTP verification successful." if valid else "Invalid OTP."

                secret_bytes = secret.get().encode("utf-8")
                if not secret_bytes:
                    raise ValueError("Enter the shared secret.")

                if selected == "HOTP":
                    valid = verify_hotp(code, secret_bytes, self.hotp_counter)
                    if valid:
                        self.hotp_counter += 1
                        self.hotp_value = None
                    return "HOTP verification successful." if valid else "Invalid HOTP."

                valid = verify_totp(code, secret_bytes)
                return "TOTP verification successful." if valid else "Invalid or expired TOTP."

            self._run(result, work)

        def verify_expired():
            def work():
                if method.get() != "TOTP":
                    raise ValueError("Select TOTP to simulate an expired / out-of-window code.")
                code = entered.get().strip()
                if not code:
                    raise ValueError("Enter the TOTP code to verify.")
                secret_bytes = secret.get().encode("utf-8")
                if not secret_bytes:
                    raise ValueError("Enter the shared secret.")
                valid = verify_totp(code, secret_bytes, timestamp=int(time.time()) + 120)
                return "TOTP verification successful." if valid else "Expired / out-of-window TOTP rejected (+120s)."

            self._run(result, work)

        buttons = ctk.CTkFrame(p, fg_color="transparent")
        buttons.pack(anchor="w")
        self._button(buttons, "Generate Code", generate)
        self._button(buttons, "Verify Code", verify, "#334155")
        self._button(buttons, "Verify Expired (+120s)", verify_expired, "#475569", width=180)

        ctk.CTkLabel(
            p,
            text="For HOTP and TOTP, the sender and verifier must share the same secret. TOTP is time-based and may expire; use the same secret when generating and verifying.",
            text_color=self.MUTED, font=("Arial", 11), wraplength=900, justify="left"
        ).pack(anchor="w", padx=22, pady=(5, 18))


if __name__ == "__main__":
    app = CryptoApp()
    app.mainloop()
