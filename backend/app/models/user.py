# This file defines the User model for the application, which represents a user in the database. 
# It uses SQLAlchemy to define the structure of the users table, including columns for id, username, email, and password. 
# The User model inherits from the Base class, which is defined in the app.database module.

from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database  import Base 


class User(Base): 
    __tablename__ = "users" 

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)

    places = relationship("Place", back_populates="owner")

    categories = relationship("Category", back_populates="owner")