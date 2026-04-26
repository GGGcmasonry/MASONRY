import pytest

from auth.exceptions import TokenExpiredError, TokenInvalidError
from auth.tokens import create_token, verify_token

SECRET = "test-secret-key-12345"
USER_ID = "user-abc-123"


def test_create_token_returns_string():
    assert isinstance(create_token(USER_ID, SECRET), str)


def test_create_token_has_three_parts():
    assert len(create_token(USER_ID, SECRET).split(".")) == 3


def test_verify_token_returns_user_id():
    token = create_token(USER_ID, SECRET)
    assert verify_token(token, SECRET) == USER_ID


def test_verify_token_wrong_secret_raises():
    token = create_token(USER_ID, SECRET)
    with pytest.raises(TokenInvalidError):
        verify_token(token, "wrong-secret")


def test_verify_token_tampered_payload_raises():
    parts = create_token(USER_ID, SECRET).split(".")
    tampered = f"{parts[0]}.{parts[1]}X.{parts[2]}"
    with pytest.raises(TokenInvalidError):
        verify_token(tampered, SECRET)


def test_verify_token_tampered_signature_raises():
    parts = create_token(USER_ID, SECRET).split(".")
    tampered = f"{parts[0]}.{parts[1]}.{parts[2]}X"
    with pytest.raises(TokenInvalidError):
        verify_token(tampered, SECRET)


def test_verify_token_too_many_parts_raises():
    with pytest.raises(TokenInvalidError):
        verify_token("a.b.c.d.e", SECRET)


def test_verify_token_too_few_parts_raises():
    with pytest.raises(TokenInvalidError):
        verify_token("only.twoparts", SECRET)


def test_verify_token_empty_raises():
    with pytest.raises(TokenInvalidError):
        verify_token("", SECRET)


def test_verify_expired_token_raises():
    token = create_token(USER_ID, SECRET, expiry_seconds=-1)
    with pytest.raises(TokenExpiredError):
        verify_token(token, SECRET)


def test_verify_long_lived_token():
    token = create_token(USER_ID, SECRET, expiry_seconds=86400)
    assert verify_token(token, SECRET) == USER_ID


def test_different_users_produce_different_tokens():
    assert create_token("user1", SECRET) != create_token("user2", SECRET)
