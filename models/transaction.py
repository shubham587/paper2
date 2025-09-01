
from sqlalchemy import Column, Integer, String, ForeignKey, DECIMAL, DateTime, Text, Float
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    transaction_type = Column(String(20), nullable=False)
    amount = Column(Float, nullable=False)
    description = Column(Text)
    reference_transaction_id = Column(Integer, nullable=True)
    recipient_user_id = Column(Integer, nullable=True)
    created_at = Column(String, default=datetime.now)

    # Back-populate the relationship in User model
    user = relationship("User", back_populates="transactions")