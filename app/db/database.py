from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# URL OF DATA BASE (contains ->  user, password, server, port and database name)
DATABASE_URL = "postgresql+psycopg://taskflow:taskflow_dev@localhost:5432/taskflow"

# Variable to manage conections with python app and PostgreSQL (SQL engine for manage conections)
engine = create_engine(DATABASE_URL)

# Variable to create sessions for CRUD operations in database
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

# Class for Tasks
class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()