from pydantic import BaseModel, Field
from decimal import Decimal
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    balance: Decimal

    class Config:
        from_attributes = True

class DepositRequest(BaseModel):
    user_id: int
    amount: Decimal = Field(..., gt=0, description="O valor deve ser maior que zero")

class TransferRequest(BaseModel):
    sender_id: int
    receiver_id: int
    amount: Decimal = Field(..., gt=0, description="O valor deve ser maior que zero")

class TransactionResponse(BaseModel):
    id: int
    sender_id: Optional[int]
    receiver_id: int
    amount: Decimal
    created_at: datetime

    class Config:
        from_attributes = True
