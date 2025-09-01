from fastapi import FastAPI, HTTPException, Depends, status, APIRouter
from database import get_db, Base, engine
from sqlalchemy.orm import Session
from models import User, Transaction
from schemas import TransferRequest, TransferResponse, InsufficientBalanceResponse
from typing import List
from .wallet import add_money, get_wallet_balance, withdraw_money
from .transaction import get_transaction_detail
from .users import get_user

from schemas import WalletResponse, WalletTransactionResponse, TransactionType, WalletTransactionCreate


router = APIRouter(
    prefix="/transfer",
    tags=["transfer"],
)

@router.post("/", response_model=TransferResponse, status_code=status.HTTP_200_OK)
def transfer_money(transfer: TransferRequest, db: Session = Depends(get_db)):
    if transfer.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")
    
    sender = db.query(User).filter(User.id == transfer.sender_user_id).first()
    if not sender:
        raise HTTPException(status_code=404, detail="Sender user not found")
    
    recipient = db.query(User).filter(User.id == transfer.recipient_user_id).first()
    if not recipient:
        raise HTTPException(status_code=404, detail="Recipient user not found")
    
    if sender.balance < transfer.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds in sender's wallet")
    
    # call the withdraw and add money functions here
    try:
        withdraw_result = withdraw_money(transfer.sender_user_id, WalletTransactionCreate(amount=transfer.amount, description=transfer.description or "Transfer to user {}".format(recipient.id)), db)
    except HTTPException as e:

        raise HTTPException(status_code=e.status_code, detail=f"Failed to withdraw from sender: {e.detail}")
        return InsufficientBalanceResponse(detail="Insufficient funds in sender's wallet", current_balance=sender.balance, attempted_withdrawal=transfer.amount), 400
    
    try:
        add_result = add_money(transfer.recipient_user_id, WalletTransactionCreate(amount=transfer.amount, description=transfer.description or "Transfer from user {}".format(sender.id)), db)
    except HTTPException as e:
        # If adding money fails, refund the sender
        add_money(transfer.sender_user_id, WalletTransactionCreate(amount=transfer.amount, description="Refund for failed transfer"), db)
        raise HTTPException(status_code=e.status_code, detail=f"Failed to add to recipient: {e.detail}")
    
    # Fetch the transaction details
    sender_transaction = db.query(Transaction).filter(Transaction.id == withdraw_result.transaction_id).first()
    recipient_transaction = db.query(Transaction).filter(Transaction.id == add_result.transaction_id).first()

    return TransferResponse(
        transfer_id=f"TR-{sender_transaction.id}-{recipient_transaction.id}",
        sender_transaction_id=sender_transaction.id,
        recipient_transaction_id=recipient_transaction.id,
        amount=transfer.amount,
        sender_new_balance=sender.balance,
        recipient_new_balance=recipient.balance,
        status="SUCCESS"
    )