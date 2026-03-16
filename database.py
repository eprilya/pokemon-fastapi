from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# database
DATABASE_URL = "postgresql://postgres:postgres@db:5432/pokemon_db"

# create connection to db
engine = create_engine(DATABASE_URL)

# session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# base class
Base = declarative_base()