# This file contains the Pydantic models for the User schema. 
# It defines the UserCreate model for creating a new user and the UserResponse model for returning user data in API responses.

from pydantic import BaseModel, EmailStr, ConfigDict

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str   

class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)


class UserUpdate(BaseModel):
    username: str
    email: EmailStr


class UserLogin(BaseModel):
    email: EmailStr
    password: str