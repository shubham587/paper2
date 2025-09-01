from pydantic import BaseModel
from typing import Optional
from enum import Enum

class TransactionType(str, Enum):
    CREDIT = "CREDIT"
    DEBIT = "DEBIT"
    TRANSFER_IN = "TRANSFER_IN"
    TRANSFER_OUT = "TRANSFER_OUT"

class WalletBase(BaseModel):
    user_id: int
    balance: float
    last_updated: Optional[str] = None

class WalletResponse(WalletBase):
    pass

class WalletTransactionResponse(BaseModel):
    transaction_id: int
    user_id: int
    amount: float
    transaction_type: TransactionType

class WalletTransactionCreate(BaseModel):
    amount: float
    description: Optional[str] = None
    recipeient_user_id: Optional[int] = None
    reference_transaction_id: Optional[int] = None