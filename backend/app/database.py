# This file is used to set up the database connection and create the SQLAlchemy engine and session.
# It defines the DATABASE_URL for connecting to the PostgreSQL database, creates the engine using create_engine,
# and sets up the SessionLocal class for creating database sessions.

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://postgres:123456@localhost:5432/travel_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try: 
        yield db
    finally: 
        db.close()