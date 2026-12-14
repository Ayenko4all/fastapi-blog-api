from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from config import config

DATABASE_URL = config.DB_URL

engine = create_engine(DATABASE_URL)

SesssionLocal = sessionmaker(bind=engine)

Base = declarative_base()


# DB Dependency
def get_db():
    db = SesssionLocal()
    try:
        yield db
    finally:
        db.close()