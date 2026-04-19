from fastapi import FastAPI, Depends 
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session 

from app.database import Base, engine, get_db  
from app.models import User, Place, Category
# from app.schemas import UserCreate, UserResponse, UserUpdate
from app.routers.user import router as user_router
from app.routers.auth import router as auth_router
from app.routers.place import router as place_routrer
from app.routers.category import router as category_router




app = FastAPI()
Base.metadata.create_all(bind=engine)

# Cấu hình CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Cho phép tất cả các nguồn (để test cho nhanh)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user_router)
app.include_router(auth_router)
app.include_router(place_routrer)
app.include_router(category_router)

@app.get("/")
def read_root():
    return {"message": "Hello Travel App"}


