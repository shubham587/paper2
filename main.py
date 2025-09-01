from fastapi import FastAPI, HTTPException, Depends, status
from database import get_db, Base, engine
from sqlalchemy.orm import Session
from models.users import User
from schemas.user import UserCreate, UserBase
from typing import List
from routers.users import router as users_router
from routers.wallet import router as wallet_router
from routers.transaction import router as transaction_router
from routers.transfer import router as transfer_router

app = FastAPI(
    title="My API",
    description="This is a sample API to demonstrate FastAPI features.",
    version="1.0.0",
)

Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return {"Hello": "World"}

app.include_router(users_router)
app.include_router(wallet_router)
app.include_router(transaction_router)
app.include_router(transfer_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

