
import hmac
import hashlib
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

    counter_bytes = struct.pack(">Q", counter)

    hmac_digest = hmac.new(
        secret,
        counter_bytes,
        hashlib.sha1
    ).digest()

    offset = hmac_digest[-1] & 0x0F

    binary_code = (
        ((hmac_digest[offset] & 0x7F) << 24)
        | ((hmac_digest[offset + 1] & 0xFF) << 16)
        | ((hmac_digest[offset + 2] & 0xFF) << 8)
        | (hmac_digest[offset + 3] & 0xFF)
    )

    otp = binary_code % (10 ** digits)

    return str(otp).zfill(digits)


def verify_hotp(input_otp, secret, counter, digits=6):
    """Verify an HOTP value."""

    if not isinstance(input_otp, str):
        raise TypeError("OTP must be a string.")

    expected_otp = generate_hotp(secret, counter, digits)

    return hmac.compare_digest(input_otp, expected_otp)
