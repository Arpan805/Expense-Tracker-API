from contextlib import asynccontextmanager
from fastapi import FastAPI
from database import create_tables
from routes.crud import router as Expense_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Lifespan started")
    create_tables()
    print("DATABASE has been created")
    yield
    # Shut Down messege
    print("Shutting Down...")

app = FastAPI(
    title= "Expense Tracking API",
    description= "Expense Tracker with Basic CRUD Operations",
    lifespan= lifespan
)

app.include_router(Expense_router)

@app.get("/")
def root():
    create_tables()
    return {
        "messege" : "WELCOME TO EXPENSE_TRACKER.IO"
    }


