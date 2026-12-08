from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from . import models, schemas
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Digital Wallet API",
    description="API de carteira digital e transferências financeiras com FastAPI e PostgreSQL",
    version="1.0.0"
)

@app.get("/")
def health_check():
    return {"status": "online", "message": "Digital Wallet API is running!"}

@app.post("/users/", response_model=schemas.UserResponse, status_code=201)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="E-mail já cadastrado")
    
    new_user = models.User(name=user.name, email=user.email, balance=0.00)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.get("/users/{user_id}", response_model=schemas.UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return user

@app.post("/deposit/", response_model=schemas.TransactionResponse)
def deposit(request: schemas.DepositRequest, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == request.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    user.balance += request.amount
    transaction = models.Transaction(
        sender_id=None,
        receiver_id=user.id,
        amount=request.amount
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction

@app.post("/transfer/", response_model=schemas.TransactionResponse)
def transfer(request: schemas.TransferRequest, db: Session = Depends(get_db)):
    if request.sender_id == request.receiver_id:
        raise HTTPException(status_code=400, detail="Não é possível transferir para a mesma conta")

    sender = db.query(models.User).filter(models.User.id == request.sender_id).first()
    receiver = db.query(models.User).filter(models.User.id == request.receiver_id).first()

    if not sender or not receiver:
        raise HTTPException(status_code=404, detail="Remetente ou destinatário não encontrado")

    if sender.balance < request.amount:
        raise HTTPException(status_code=400, detail="Saldo insuficiente para realizar a transferência")

    sender.balance -= request.amount
    receiver.balance += request.amount

    transaction = models.Transaction(
        sender_id=sender.id,
        receiver_id=receiver.id,
        amount=request.amount
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction

@app.get("/users/{user_id}/transactions", response_model=List[schemas.TransactionResponse])
def get_transactions(user_id: int, db: Session = Depends(get_db)):
    transactions = db.query(models.Transaction).filter(
        (models.Transaction.sender_id == user_id) | (models.Transaction.receiver_id == user_id)
    ).all()
    return transactions
