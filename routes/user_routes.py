from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.user_model import User
from schema.user_schema import CreateUser, LoginUser
from controlers.auth import verify_password, create_access_token, hash_password

router = APIRouter()


@router.post("/signup")
def signup(user: CreateUser, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.user_email == user.user_email).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = User(
        user_email=user.user_email,
        hashed_password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    return {"message":"User Created Successfully"}

@router.post("/login")
def login(user: LoginUser, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.user_email == user.user_email).first()

    if not existing_user:
        raise HTTPException(status_code=400, detail="User does not exist")

    if not verify_password(user.password, existing_user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect password")

    access_token = create_access_token(
        data={"sub": existing_user.user_email}
    )

    return {"access_token": access_token, "token_type": "bearer"}