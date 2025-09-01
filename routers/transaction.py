from fastapi import FastAPI, APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from models import User, Transaction
from schemas import TransactionResponse, TransactionType, TransactionBase, TransactionListResponse , TransactionDetailResponse
from typing import List

router = APIRouter(
    prefix="/transactions",
    tags=["transactions"],
)

# GET /transactions/{user_id}?page=1&limit=10
@router.get("/{user_id}", response_model=List[TransactionResponse], status_code=status.HTTP_200_OK)
def get_transactions(user_id: int, page: int = 1, limit: int = 10, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    offset = (page - 1) * limit
    transactions = db.query(Transaction).filter(Transaction.user_id == user_id).offset(offset).limit(limit).all()
    return transactions


# GET /transactions/detail/{transaction_id}
@router.get("/detail/{transaction_id}", response_model=TransactionDetailResponse, status_code=status.HTTP_200_OK)
def get_transaction_detail(transaction_id: int, db: Session = Depends(get_db)):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    
    return TransactionDetailResponse(
        id=transaction.id,
        user_id=transaction.user_id,
        recipient_user_id=transaction.recipient_user_id or None,
        reference_transaction_id=transaction.reference_transaction_id or None,
        created_at=transaction.created_at,
        description=transaction.description,
        transaction_type=transaction.transaction_type,
        amount=transaction.amount
    )
