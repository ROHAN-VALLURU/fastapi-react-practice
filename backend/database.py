# # from sqlalchemy import create_engine
# # from sqlalchemy.orm import sessionmaker


# # db_url = "postgresql://postgres:12345@localhost:5432/telsuko"
# # engine = create_engine(db_url)
# # SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base

# # PostgreSQL database URL
# DATABASE_URL = "postgresql://postgres:12345@localhost:5432/telusko"

# # Create engine
# engine = create_engine(DATABASE_URL)

# # Session factory
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# # Base class for models
# Base = declarative_base()

# # Dependency for FastAPI routes
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# PostgreSQL database URL
DATABASE_URL = "postgresql://postgres:12345@localhost:5432/telusko"

# Create engine
engine = create_engine(DATABASE_URL)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()

# Dependency for FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
