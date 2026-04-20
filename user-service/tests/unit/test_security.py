from app.core.security import get_password_hash, verify_password


def test_password_hashing():
    password = "secure_password_123"
    hashed = get_password_hash(password)
    assert hashed != password
    assert verify_password(password, hashed)


def test_password_verification_fails_for_wrong_password():
    password = "secure_password_123"
    wrong_password = "wrong_password_456"
    hashed = get_password_hash(password)
    assert not verify_password(wrong_password, hashed)


def test_create_access_token():
    from app.core.security import create_access_token, decode_token

    user_id = 1
    token = create_access_token(user_id)
    payload = decode_token(token)
    assert payload["sub"] == str(user_id)
    assert payload["type"] == "access"


def test_create_refresh_token():
    from app.core.security import create_refresh_token, decode_token

    user_id = 1
    token = create_refresh_token(user_id)
    payload = decode_token(token)
    assert payload["sub"] == str(user_id)
    assert payload["type"] == "refresh"


def test_decode_invalid_token():
    from app.core.security import decode_token
    from app.core.exceptions import InvalidTokenError

    import pytest
    with pytest.raises(InvalidTokenError):
        decode_token("invalid.token.here")
