from pydantic import BaseModel
from typing import Optional
from enum import Enum
from .wallet import TransactionType



class TransferRequest(BaseModel):
    sender_user_id: int
    recipient_user_id: int
    amount: float
    description: Optional[str] = None



class TransferResponse(BaseModel):
    transfer_id: str
    sender_transaction_id: int
    recipient_transaction_id: int
    amount: float
    sender_new_balance: float
    recipient_new_balance: float
    status: str


class InsufficientBalanceResponse(BaseModel):
    error: str
    current_balance: float
    required_amount: float