
import time
import hmac

from modern.hotp import generate_hotp


def generate_totp(secret, interval=30, digits=6, timestamp=None):
    """Generate a Time-Based One-Time Password."""

    if not isinstance(secret, bytes) or len(secret) == 0:
        raise ValueError("Secret must be non-empty bytes.")

    if isinstance(interval, bool) or not isinstance(interval, int):
        raise TypeError("Interval must be an integer.")

    if interval <= 0:
        raise ValueError("Interval must be positive.")

    if timestamp is None:
        timestamp = int(time.time())

    if isinstance(timestamp, bool) or not isinstance(timestamp, int):
        raise TypeError("Timestamp must be an integer.")

    if timestamp < 0:
        raise ValueError("Timestamp cannot be negative.")

    counter = timestamp // interval

    return generate_hotp(secret, counter, digits)


def verify_totp(
    input_otp,
    secret,
    interval=30,
    digits=6,
    window=1,
    timestamp=None
):
    """Verify a TOTP allowing a small time window."""

    if not isinstance(input_otp, str):
        raise TypeError("OTP must be a string.")

    if isinstance(window, bool) or not isinstance(window, int):
        raise TypeError("Window must be an integer.")

    if window < 0:
        raise ValueError("Window cannot be negative.")

    if timestamp is None:
        timestamp = int(time.time())

    if isinstance(timestamp, bool) or not isinstance(timestamp, int):
        raise TypeError("Timestamp must be an integer.")

    if timestamp < 0:
        raise ValueError("Timestamp cannot be negative.")

    current_counter = timestamp // interval

    for offset in range(-window, window + 1):
        counter = current_counter + offset

        if counter < 0:
            continue

        expected_otp = generate_hotp(secret, counter, digits)

        if hmac.compare_digest(input_otp, expected_otp):
            return True

    return False
