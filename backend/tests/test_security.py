import pytest
from pydantic import ValidationError

from app.core.config import Settings
from app.core.security import (
    create_access_token,
    decode_token,
    get_password_hash,
    verify_password,
)

# Hash of "admin123" from sql/04_seed.sql
SEED_ADMIN_HASH = "$2b$12$7d/5J6aEmsRKERmnvZkMoOaF8Kwo6/lHXcd8Ga07jk.ExDYHNLk9y"


def test_password_hash_roundtrip():
    hashed = get_password_hash("s3cret!")
    assert hashed != "s3cret!"
    assert verify_password("s3cret!", hashed)
    assert not verify_password("wrong", hashed)


def test_seed_hash_still_verifies():
    assert verify_password("admin123", SEED_ADMIN_HASH)


def test_verify_password_rejects_malformed_hash():
    assert verify_password("anything", "not-a-bcrypt-hash") is False


def test_token_roundtrip():
    token = create_access_token("42")
    payload = decode_token(token)
    assert payload is not None
    assert payload["sub"] == "42"


def test_expired_token_is_rejected():
    token = create_access_token("42", expires_minutes=-1)
    assert decode_token(token) is None


def test_tampered_token_is_rejected():
    token = create_access_token("42")
    assert decode_token(token[:-2] + "xx") is None


@pytest.mark.parametrize("secret", ["CHANGE_ME_IN_PRODUCTION", "short"])
def test_weak_jwt_secret_is_refused(secret, monkeypatch):
    monkeypatch.setenv("JWT_SECRET_KEY", secret)
    with pytest.raises(ValidationError):
        Settings()
