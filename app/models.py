from sqlalchemy import Column, Integer, String
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, autoincrement=True, primary_key=True, nullable=False)
    user_name = Column(String[50], nullable=False)
    email = Column(String[100], unique=True, nullable=False)
    hash_password = Column(String[255], nullable=False)


