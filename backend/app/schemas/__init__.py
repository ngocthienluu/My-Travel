# This file is used to import all the schemas from the current directory. 
# It allows us to easily import the schemas in other parts of the application by importing them from this file.

from .user import UserCreate, UserResponse, UserUpdate, UserLogin
from .place import PlaceCreate, PlaceResponse
from .category import CategoryCreate, CategoryResponse