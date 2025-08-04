from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = 'sqlite:///./blog.db'

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(bind=engine,autocommit = False, autoflush=False)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal() #Give me a temporary connection to the database so I can do stuff like insert, query, update, or delete
    try:
        yield db
    finally:
        db.close()