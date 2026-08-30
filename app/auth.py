from datetime import datetime, timedelta, timezone
import jwt
import os
from dotenv import load_dotenv
load_dotenv()      #Read the variables stored inside .env and make them available to my application
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User


SECRET_KEY = os.getenv("SECRET_KEY")    #Now Python gets the value from .env.
ALGORITHM = "HS256"          #This tells PyJWT which signing algorithm to use
ACCESS_TOKEN_EXPIRE_MINUTES = 30




oauth2_scheme = OAuth2PasswordBearer(    #to read:Authorization: Bearer <token>
    tokenUrl="/users/login"                #It tells FastAPI:When an endpoint needs authentication, look for a Bearer token in the Authorization header.
)


def create_access_token(user_id: int) -> str:
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {                 #We're putting information inside the JWT
        "sub": str(user_id),     # sub means subject, which is the user ID in this case
        "exp": expire
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={
            "WWW-Authenticate": "Bearer"
        }
    )

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("sub")

        if user_id is None:
            raise credentials_exception

        user_id = int(user_id)

    except (jwt.InvalidTokenError, ValueError):
        raise credentials_exception

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None:
        raise credentials_exception

    return user


def get_current_admin(
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    return current_user



