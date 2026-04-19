from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True) # Name of the category (e.g., "Beach", "Mountain", "City", etc.)
    user_id = Column(Integer, ForeignKey("users.id")) # Foreign key to the User who created this category

    # Relationship to the User model (many-to-one)
    owner = relationship("User", back_populates="categories")
    # Relationship to the Place model (one-to-many)
    places = relationship("Place", back_populates="category", cascade="all, delete")