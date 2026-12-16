import hashlib
import hmac
import struct


def generate_hotp(secret, counter, digits=6):
    """Generate an HOTP using HMAC-SHA1."""
    if not isinstance(secret, bytes) or len(secret) == 0:
        raise ValueError("Secret must be non-empty bytes.")
    if isinstance(counter, bool) or not isinstance(counter, int):
        raise TypeError("Counter must be an integer.")
    if counter < 0 or counter > 0xFFFFFFFFFFFFFFFF:
        raise ValueError("Counter must be between 0 and 2^64-1.")
    if isinstance(digits, bool) or not isinstance(digits, int):
        raise TypeError("Digits must be an integer.")
    if digits < 6 or digits > 8:
        raise ValueError("Digits must be between 6 and 8.")
    digest = hmac.new(secret, struct.pack(">Q", counter), hashlib.sha1).digest()
    # Dynamic truncation (RFC 4226): low nibble of last byte is the offset
    offset = digest[-1] & 0x0F
    binary_code = struct.unpack(">I", digest[offset:offset + 4])[0] & 0x7FFFFFFF
    return str(binary_code % (10 ** digits)).zfill(digits)


def verify_hotp(input_otp, secret, counter, digits=6):
    """Verify an HOTP value."""
    if not isinstance(input_otp, str):
        raise TypeError("OTP must be a string.")
    expected_otp = generate_hotp(secret, counter, digits)
    return hmac.compare_digest(input_otp, expected_otp)
