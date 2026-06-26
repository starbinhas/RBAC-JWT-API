from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from app import db
from app.schemas import UserCreate, UserPublic, Token
from app.security import hash_password, verify_password, create_access_token

from app.deps import get_current_user

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
def register(payload: UserCreate):
    if db.get_user(payload.username):
        raise HTTPException(
            status_code = status.HTTP_409_CONFLICT,
            detail = "Username already taken"
        )
    user = db.create_user(
        username = payload.username,
        hashed_password = hash_password(payload.password),
        role = payload.role.value
    )
    return user


@router.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = db.get_user(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Incorrect username or password"
        )
    token = create_access_token(subject=user["username"], role=user["role"])
    return Token(access_token=token)

@router.get("/me", response_model=UserPublic)
def read_me(current_user: dict = Depends(get_current_user)):
    return current_user