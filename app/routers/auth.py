from fastapi import APIRouter, Depends, status, HTTPException
from app.schemas.auth import LoginRequest,RegisterRequest
from app.database.database import get_db
from app.models.user import User
from app.core.security import verify_password,create_access_token,hash_password

router = APIRouter()

@router.post("/login")
def login(data: LoginRequest, db = Depends(get_db)):
    user = db.query(User).filter(
        User.username == data.username
    ).first()

    if user is None:
        return {"message": "USER NOT FOUND"}

    if not user.is_active:
        return {"message": "THIS ACCOUNT DOES NOT EXIST"}

    if not verify_password(data.password, user.password_hash):
        return {"message": "INVALID CREDENTIALS"}

    access_token = create_access_token(user.user_id)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.post("/register")
def register(data: RegisterRequest, db=Depends(get_db)):
    existing_user = db.query(User).filter(
        User.username == data.username
    ).first()
    existing_mail = db.query(User).filter(
        User.email == data.email
    ).first()

    if existing_user is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="USERNAME ALREADY EXISTS"
        )

    if existing_mail is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="EMAIL ALREADY EXISTS"
        )

    hashed_password = hash_password(data.password)

    new_user = User(
        username=data.username,
        email=data.email,
        password_hash=hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {
        "user_id": new_user.user_id,
        "username": new_user.username,
        "email": new_user.email
    }