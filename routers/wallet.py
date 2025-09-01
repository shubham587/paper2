from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from models import User, Transaction
from schemas import WalletResponse, WalletTransactionResponse, TransactionType, WalletTransactionCreate
from typing import List

router = APIRouter(
    prefix="/wallet",
    tags=["wallet"],
)
# GET /wallet/{user_id}/balance

@router.get("/{user_id}/balance", response_model=WalletResponse, status_code=status.HTTP_200_OK)
def get_wallet_balance(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return WalletResponse(
        user_id=user.id,
        balance=user.balance,
        last_updated=user.updated_at
    )

# POST /wallet/{user_id}/add-money
@router.post("/{user_id}/add-money", response_model=WalletTransactionResponse, status_code=status.HTTP_200_OK)
def add_money(user_id: int, transaction: WalletTransactionCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if transaction.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")
    
    print("Current balance:", type(user.balance), user.balance)
    print("Adding amount:", type(transaction.amount), transaction.amount)

    user.balance += transaction.amount


    db_transaction = Transaction(
        user_id=user.id,
        amount=transaction.amount,
        transaction_type=TransactionType.CREDIT.value,
        description=transaction.description or "Added money",
        reference_transaction_id=None,
        recipient_user_id=user.id
    )
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    db.refresh(user)
    
    return WalletTransactionResponse(
        transaction_id=db_transaction.id,
        user_id=user.id,
        amount=db_transaction.amount,
        transaction_type=db_transaction.transaction_type
    )

# POST /wallet/{user_id}/withdraw

@router.post("/{user_id}/withdraw", status_code=status.HTTP_201_CREATED)
def withdraw_money(user_id: int, transaction: WalletTransactionCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if user.balance < transaction.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")
    
    user.balance -= transaction.amount
    
    db_transaction = Transaction(
        user_id=user.id,
        amount=transaction.amount,
        transaction_type=TransactionType.DEBIT.value,
        description=transaction.description or "Withdrawn money",
        reference_transaction_id=None,
        recipient_user_id=user.id
    )
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    db.refresh(user)
    
    return WalletTransactionResponse(
        transaction_id=db_transaction.id,
        user_id=user.id,
        amount=db_transaction.amount,
        transaction_type=db_transaction.transaction_type
    )