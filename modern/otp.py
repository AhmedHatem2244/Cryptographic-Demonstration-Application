
import secrets
import string


def generate_otp(length=6):
    """Generate a cryptographically secure numeric OTP."""

    if isinstance(length, bool) or not isinstance(length, int):
        raise TypeError("OTP length must be an integer.")

    if length < 4 or length > 10:
        raise ValueError("OTP length must be between 4 and 10.")

    digits = string.digits

    return ''.join(
        secrets.choice(digits)
        for _ in range(length)
    )


def verify_otp(input_otp, generated_otp):
    """Compare an entered OTP with the generated OTP."""

    if not isinstance(input_otp, str):
        raise TypeError("Input OTP must be a string.")

    if not isinstance(generated_otp, str):
        raise TypeError("Generated OTP must be a string.")

    return secrets.compare_digest(
        input_otp,
        generated_otp
    )
