import pytest

from auth.exceptions import (
    InvalidCredentialsError,
    TokenInvalidError,
    UserAlreadyExistsError,
    UserNotFoundError,
)
from auth.service import AuthService


@pytest.fixture
def auth():
    return AuthService(secret_key="test-secret-key-for-tests")


def test_register_returns_user(auth):
    user = auth.register("alice", "alice@example.com", "password123")
    assert user.username == "alice"
    assert user.email == "alice@example.com"


def test_register_assigns_unique_id(auth):
    user = auth.register("alice", "alice@example.com", "password123")
    assert user.id is not None and len(user.id) > 0


def test_register_hashes_password(auth):
    user = auth.register("alice", "alice@example.com", "password123")
    assert user.hashed_password != "password123"
    assert "password123" not in user.hashed_password


def test_register_duplicate_username_raises(auth):
    auth.register("alice", "alice@example.com", "password123")
    with pytest.raises(UserAlreadyExistsError):
        auth.register("alice", "other@example.com", "otherpassword")


def test_login_returns_token_string(auth):
    auth.register("bob", "bob@example.com", "securepass")
    token = auth.login("bob", "securepass")
    assert isinstance(token, str) and len(token) > 0


def test_login_wrong_password_raises(auth):
    auth.register("bob", "bob@example.com", "securepass")
    with pytest.raises(InvalidCredentialsError):
        auth.login("bob", "wrongpassword")


def test_login_nonexistent_user_raises(auth):
    with pytest.raises(InvalidCredentialsError):
        auth.login("nobody", "anypassword")


def test_verify_session_valid_token_returns_user_id(auth):
    user = auth.register("carol", "carol@example.com", "mypassword")
    token = auth.login("carol", "mypassword")
    assert auth.verify_session(token) == user.id


def test_verify_session_invalid_token_raises(auth):
    with pytest.raises(Exception):
        auth.verify_session("totally.invalid.token")


def test_logout_revokes_token(auth):
    auth.register("eve", "eve@example.com", "pass123")
    token = auth.login("eve", "pass123")
    auth.logout(token)
    with pytest.raises(TokenInvalidError):
        auth.verify_session(token)


def test_get_user_returns_correct_user(auth):
    user = auth.register("frank", "frank@example.com", "pass123")
    retrieved = auth.get_user(user.id)
    assert retrieved.id == user.id
    assert retrieved.username == "frank"


def test_get_user_nonexistent_raises(auth):
    with pytest.raises(UserNotFoundError):
        auth.get_user("nonexistent-id-12345")


def test_multiple_users_have_unique_ids(auth):
    u1 = auth.register("user1", "u1@example.com", "pass1")
    u2 = auth.register("user2", "u2@example.com", "pass2")
    assert u1.id != u2.id


def test_multiple_user_sessions_independent(auth):
    u1 = auth.register("user1", "u1@example.com", "pass1")
    u2 = auth.register("user2", "u2@example.com", "pass2")
    t1 = auth.login("user1", "pass1")
    t2 = auth.login("user2", "pass2")
    assert t1 != t2
    assert auth.verify_session(t1) == u1.id
    assert auth.verify_session(t2) == u2.id


def test_logout_does_not_affect_other_tokens(auth):
    auth.register("user1", "u1@example.com", "pass1")
    auth.register("user2", "u2@example.com", "pass2")
    t1 = auth.login("user1", "pass1")
    t2 = auth.login("user2", "pass2")
    auth.logout(t1)
    with pytest.raises(TokenInvalidError):
        auth.verify_session(t1)
    # t2 should still be valid
    assert auth.verify_session(t2) is not None
