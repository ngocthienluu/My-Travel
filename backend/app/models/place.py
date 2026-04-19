

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Place(Base):
    __tablename__ = "places"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)
    description = Column(String)

    latitude = Column(String)
    longitude = Column(String)

    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="places")

    category_id = Column(Integer, ForeignKey("categories.id"))
    category = relationship("Category", back_populates="places")