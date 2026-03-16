import os

from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from passlib.hash import bcrypt
from dotenv import load_dotenv


load_dotenv()

DATABASE_URL = os.getenv("AIVEN_MYSQL_REPODROP_AUTH_SERVICES")

engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = os.getenv("USERS_TABLE")

    user_id = Column(Integer, primary_key=True, index=True)
    mail = Column(String(255), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)


Base.metadata.create_all(bind=engine)


db = SessionLocal()

dummy_users = [
    User(mail="alice@example.com", hashed_password="henrytheking"),
    User(mail="bob@example.com", hashed_password="bobthecat"),
]

db.add_all(dummy_users)
db.commit()
db.close()