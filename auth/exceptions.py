class AuthError(Exception):
    pass


class InvalidCredentialsError(AuthError):
    pass


class TokenExpiredError(AuthError):
    pass


class TokenInvalidError(AuthError):
    pass


class UserNotFoundError(AuthError):
    pass


class UserAlreadyExistsError(AuthError):
    pass
