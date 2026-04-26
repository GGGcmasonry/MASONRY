from typing import Dict

from .exceptions import (
    InvalidCredentialsError,
    TokenInvalidError,
    UserAlreadyExistsError,
    UserNotFoundError,
)
from .models import User
from .passwords import hash_password, verify_password
from .tokens import create_token, verify_token

DEFAULT_SECRET_KEY = "change-this-in-production"


class AuthService:
    def __init__(self, secret_key: str = DEFAULT_SECRET_KEY):
        self._secret_key = secret_key
        self._users_by_id: Dict[str, User] = {}
        self._users_by_username: Dict[str, User] = {}
        self._revoked_tokens: set = set()

    def register(self, username: str, email: str, password: str) -> User:
        if username in self._users_by_username:
            raise UserAlreadyExistsError(f"User '{username}' already exists")
        user = User(
            username=username,
            email=email,
            hashed_password=hash_password(password),
        )
        self._users_by_id[user.id] = user
        self._users_by_username[username] = user
        return user

    def login(self, username: str, password: str) -> str:
        user = self._users_by_username.get(username)
        if not user or not verify_password(password, user.hashed_password):
            raise InvalidCredentialsError("Invalid username or password")
        return create_token(user.id, self._secret_key)

    def verify_session(self, token: str) -> str:
        if token in self._revoked_tokens:
            raise TokenInvalidError("Token has been revoked")
        return verify_token(token, self._secret_key)

    def logout(self, token: str) -> None:
        self._revoked_tokens.add(token)

    def get_user(self, user_id: str) -> User:
        user = self._users_by_id.get(user_id)
        if not user:
            raise UserNotFoundError(f"User '{user_id}' not found")
        return user
