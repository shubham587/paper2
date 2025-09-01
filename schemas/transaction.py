from pydantic import BaseModel
from typing import Optional
from enum import Enum


class TransactionType(str, Enum):
    CREDIT = "CREDIT"
    DEBIT = "DEBIT"
    TRANSFER_IN = "TRANSFER_IN"
    TRANSFER_OUT = "TRANSFER_OUT"

class TransactionBase(BaseModel):
    transaction_type: str
    amount: float
    description: Optional[str] = None
    created_at: Optional[str] = None

class TransactionResponse(TransactionBase):
    id : int

class TransactionListResponse(BaseModel):
    transactions: list[TransactionResponse]
    total: int
    page: int
    limit: int


class TransactionDetailResponse(TransactionResponse):
    user_id: int
    recipient_user_id: Optional[int] = None
    reference_transaction_id: Optional[int] = None
    created_at: str
    description: Optional[str] = None
    transaction_type: TransactionType
    amount: float
    id: int
