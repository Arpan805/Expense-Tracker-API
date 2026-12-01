from sqlmodel import SQLModel,Field
from typing import Optional
from datetime import datetime, timezone


class Expense(SQLModel, table=True):
    id : Optional [int] = Field(default=None, primary_key=True)
    amount : float 
    category : str = Field(index=True)
    description : str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class ExpenseCreate(SQLModel):
    amount: float 
    category: str
    description: str

class ExpenseRead(SQLModel):
    id: int
    amount: float
    category: str
    description: str
    created_at: datetime

class ExpenseUpdate(SQLModel):
    amount: Optional[float] = Field(default=None)
    category: Optional[str] = Field(default=None)
    description: Optional[str] = Field(default=None)