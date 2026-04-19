
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.schemas import UserLogin, UserResponse
from app.security import verify_password, create_access_token, get_current_user


router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login")
def login(data: UserLogin, db: Session = Depends(get_db)):
    
    user = db.query(User).filter(User.email == data.email).first()
    
    if user is None: 
        raise HTTPException(status_code=400, detail = "Invalid email or password!")
    
    if not verify_password(data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail = "Invalid email or password!")
    
    access_token = create_access_token(data={"sub": user.email})

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user