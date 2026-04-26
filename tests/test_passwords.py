import pytest

from auth.passwords import hash_password, verify_password


def test_hash_password_returns_string():
    assert isinstance(hash_password("mysecret"), str)


def test_hash_password_not_plaintext():
    pw = "mysecretpassword"
    assert pw not in hash_password(pw)


def test_hash_password_format():
    parts = hash_password("test").split("$")
    assert len(parts) == 4
    assert parts[0] == "pbkdf2_sha256"


def test_verify_correct_password():
    pw = "correcthorsebatterystaple"
    assert verify_password(pw, hash_password(pw)) is True


def test_verify_wrong_password():
    assert verify_password("wrong", hash_password("correct")) is False


def test_hash_unique_per_call():
    pw = "samepassword"
    assert hash_password(pw) != hash_password(pw)


def test_verify_empty_string_password():
    hashed = hash_password("")
    assert verify_password("", hashed) is True
    assert verify_password("notempty", hashed) is False


def test_verify_long_password():
    pw = "a" * 1000
    hashed = hash_password(pw)
    assert verify_password(pw, hashed) is True
    assert verify_password(pw[:-1], hashed) is False


def test_verify_invalid_hash_formats():
    assert verify_password("pw", "not-a-valid-hash") is False
    assert verify_password("pw", "") is False
    assert verify_password("pw", "a$b$c") is False


def test_verify_wrong_algorithm_prefix():
    hashed = hash_password("pw")
    tampered = "sha512" + hashed[len("pbkdf2_sha256"):]
    assert verify_password("pw", tampered) is False
