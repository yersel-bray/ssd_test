from datetime import timedelta

from src.infrastructure.security import create_access_token, decode_access_token, hash_password, verify_password


class TestPasswordHashing:
    def test_should_hash_password(self) -> None:
        password = "mysecurepassword"
        hashed = hash_password(password)

        assert hashed != password
        assert len(hashed) > 0

    def test_should_verify_correct_password(self) -> None:
        password = "mysecurepassword"
        hashed = hash_password(password)

        assert verify_password(password, hashed) is True

    def test_should_reject_wrong_password(self) -> None:
        hashed = hash_password("correct")

        assert verify_password("wrong", hashed) is False


class TestJWT:
    def test_should_create_and_decode_token(self) -> None:
        data = {"sub": "test@example.com"}
        token = create_access_token(data, expires_delta=timedelta(minutes=30))

        payload = decode_access_token(token)

        assert payload is not None
        assert payload["sub"] == "test@example.com"

    def test_should_return_none_for_invalid_token(self) -> None:
        payload = decode_access_token("invalid.token.here")

        assert payload is None

    def test_should_include_expiration(self) -> None:
        data = {"sub": "test@example.com"}
        token = create_access_token(data, expires_delta=timedelta(minutes=30))

        payload = decode_access_token(token)

        assert payload is not None
        assert "exp" in payload
