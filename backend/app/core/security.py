from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import Optional
from app.core.config import settings
from fastapi import HTTPException, status, Depends
from app.db.repository.user import get_user_by_user_id

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

class AuthException(HTTPException):
    def __init__(self, detail: str = "Could not authenticate."):
        super().__init__(status_code=status.HTTP_401_UNAUTHORIZED, detail=detail, headers={"WWW-Authenticate": "Bearer"})


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt

def verify_token(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise AuthException()
        return payload
    except JWTError:
        raise AuthException()


def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = verify_token(token)
    user = get_user_by_user_id(payload["sub"])
    if not user:
        raise AuthException("User not found.")
    return user
