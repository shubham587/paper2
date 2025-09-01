from sqlalchemy import Column, Integer, String, DateTime, Float
from database import Base
from datetime import datetime
from sqlalchemy.orm import relationship
from models.transaction import Transaction


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    phone_number = Column(String(15), unique=True, nullable=True)
    balance = Column(Float, default=0.0)

    created_at = Column(String, default=datetime.now)
    updated_at = Column(String, default=datetime.now, onupdate=datetime.now)

    transactions = relationship("Transaction", back_populates="user")

