from fastapi import HTTPException, status


class AppException(HTTPException):
    def __init__(self, detail: str, status_code: int = status.HTTP_400_BAD_REQUEST):
        super().__init__(status_code=status_code, detail=detail)


class UserAlreadyExistsError(AppException):
    def __init__(self, email: str):
        super().__init__(detail=f"User with email '{email}' already exists", status_code=status.HTTP_409_CONFLICT)


class InvalidCredentialsError(AppException):
    def __init__(self):
        super().__init__(detail="Invalid email or password", status_code=status.HTTP_401_UNAUTHORIZED)


class UserNotFoundError(AppException):
    def __init__(self, user_id: int):
        super().__init__(detail=f"User with id '{user_id}' not found", status_code=status.HTTP_404_NOT_FOUND)


class TokenExpiredError(AppException):
    def __init__(self):
        super().__init__(detail="Token has expired", status_code=status.HTTP_401_UNAUTHORIZED)


class InvalidTokenError(AppException):
    def __init__(self):
        super().__init__(detail="Invalid token", status_code=status.HTTP_401_UNAUTHORIZED)
