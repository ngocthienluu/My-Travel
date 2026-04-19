# This file is used to define the routes for the user-related operations. 
# It includes routes for creating a new user, retrieving all users, updating a user, and deleting a user.
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.security import hash_password
from app.database import get_db
from app.models import User
from app.schemas import UserCreate, UserResponse, UserUpdate

# This router is prefixed with "/users" and tagged with "users" for better organization in the API documentation.
router = APIRouter(prefix="/users", tags=["users"])


# This endpoint creates a new user in the database. 
# It checks if the email or username already exists and raises an HTTPException if they do.
@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    email_exist = db.query(User).filter(User.email == user.email).first()
    if email_exist:
        raise HTTPException(status_code=400, detail="Email already registered!!")
    
    username_exist = db.query(User).filter(User.username == user.username).first()
    if username_exist:
        raise HTTPException(status_code=400, detail="Username already taken!!")
    

    hashed_pw = hash_password(user.password)
    new_user = User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_pw
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# This endpoint retrieves all users from the database and returns them as a list of UserResponse models.
@router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return users


# This endpoint retrieves a user by their ID from the database and returns it as a UserResponse model.
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return user

# This endpoint retrieves a user by their ID from the database and returns it as a UserResponse model.
@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, data: UserUpdate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    user.username = data.username
    user.email = data.email

    db.commit()
    db.refresh(user)

    return user


# This endpoint deletes a user by their ID from the database and returns a success message if the user was deleted successfully, 
# or an error message if the user was not found.
@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()

    return {"message": "User deleted successfully"}