import base64
import hashlib
import hmac
import os

ALGORITHM = "pbkdf2_sha256"
ITERATIONS = 100_000
HASH_NAME = "sha256"
SALT_LENGTH = 32


def hash_password(password: str) -> str:
    salt = os.urandom(SALT_LENGTH)
    dk = hashlib.pbkdf2_hmac(HASH_NAME, password.encode("utf-8"), salt, ITERATIONS)
    salt_b64 = base64.b64encode(salt).decode("ascii")
    hash_b64 = base64.b64encode(dk).decode("ascii")
    return f"{ALGORITHM}${ITERATIONS}${salt_b64}${hash_b64}"


def verify_password(password: str, hashed: str) -> bool:
    try:
        parts = hashed.split("$")
        if len(parts) != 4:
            return False
        algorithm, iterations, salt_b64, hash_b64 = parts
        if algorithm != ALGORITHM:
            return False
        salt = base64.b64decode(salt_b64)
        stored_hash = base64.b64decode(hash_b64)
        dk = hashlib.pbkdf2_hmac(
            HASH_NAME, password.encode("utf-8"), salt, int(iterations)
        )
        return hmac.compare_digest(dk, stored_hash)
    except Exception:
        return False
