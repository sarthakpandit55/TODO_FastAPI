from sqlalchemy import Column, Integer, String
from database import Base

class User(Base):
    __tablename__ = "Users"

    user_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)