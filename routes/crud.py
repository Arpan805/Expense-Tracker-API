from fastapi import APIRouter, Depends, Query, HTTPException
from models import Expense, ExpenseCreate, ExpenseRead,ExpenseUpdate
from sqlmodel import Session, select
from database import get_session

router = APIRouter(prefix= "/expense", tags= ["Expense"])

# Create Expense
@router.post("/", response_model= ExpenseRead)
def create_Expense(exp: ExpenseCreate, session: Session = Depends(get_session)):
    new_exp = Expense(**exp.model_dump())
    session.add(new_exp)
    session.commit()
    session.refresh(new_exp)
    return new_exp


# Read Expense
@router.get("/", response_model= list[ExpenseRead])
def list_expenses(
    exp_id: int | None = Query(default= None, description= "Filter by Expense Id"),
    skip: int = Query(0, ge=0, description= "Number of expense to skip"),
    limit: int = Query(10, ge=1, le=50, description= "Max Expenses to return"),
    session: Session = Depends(get_session)
):
    query = select(Expense)
    if query is not None:
        query = query.where(Expense.id == exp_id)

    query = query.offset(skip).limit(limit)
    expense = session.exec(query)

    return expense


# Read Particular Expense

@router.get("/{exp_id}", response_model= ExpenseRead)
def get_expense(
    exp_id: int,
    session: Session = Depends(get_session)
):
    query = select(Expense).where(Expense.id == exp_id)
    expense= session.exec(query).first()
    if expense is None:
        raise HTTPException(
            status_code= 404,
            detail= f"Expense on id {exp_id} Not found"
        )
    
    return expense


# Update Expense
@router.patch("/{exp_id}",response_model= ExpenseRead)
def update_expense(
    exp_id: int,
    update: ExpenseUpdate,
    session: Session = Depends(get_session)
):
    expense = session.get(Expense, exp_id)
    if expense is None:
        raise HTTPException(
            status_code= 404,
            detail= f"Expense on id {exp_id} Not found"
        )
    
    update_data = update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(expense, key, value)

    session.add(expense)
    session.commit()
    session.refresh(expense)
    return expense


# Delete Expense
@router.delete("/{exp_id}")
def delete_expense(
    exp_id: int,
    session: Session = Depends(get_session)
):
    expense = session.get(Expense, exp_id)
    if expense is None:
        raise HTTPException(
            status_code= 404,
            detail= f"Expense on id {exp_id} Not found"
        )

    session.delete(expense)
    session.commit()

    return {
        "Messege" : f"Expense at {exp_id} is deleted"
    }   

