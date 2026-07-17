import jwt
from datetime import datetime, timedelta, timezone
from uuid import UUID

from app.core.settings.config import config


def generate_token(user_id: UUID, token_type: str = "access") -> str:
    match token_type:
        case "access":
            exp = datetime.now(timezone.utc) + timedelta(minutes=config.token.access_token_exp_minutes)
        case "refresh":
            exp = datetime.now(timezone.utc) + timedelta(days=config.token.refresh_token_exp_days)
        case _:
            raise ValueError("Invalid token type")

    payload = {
        "sub": str(user_id),
        "token_type": token_type,
        "exp": exp,
    }

    return jwt.encode(payload, config.token.secret.get_secret_value(), algorithm=config.token.algorithm)


def decode_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, config.token.secret.get_secret_value(), algorithms=[config.token.algorithm])
        return payload

    except jwt.exceptions.ExpiredSignatureError:
        raise jwt.exceptions.ExpiredSignatureError("Token has expired")

    except jwt.exceptions.InvalidTokenError:
        raise jwt.exceptions.InvalidTokenError("Invalid token")
