from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date
import models
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smart Expense Tracker API")


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Add Expense
@app.post("/expenses/")
def add_expense(title: str, amount: float, category: str, db: Session = Depends(get_db)):
    expense = models.Expense(
        title=title,
        amount=amount,
        category=category,
        date=date.today()
    )
    db.add(expense)
    db.commit()
    db.refresh(expense)
    return expense


# Get All Expenses
@app.get("/expenses/")
def get_expenses(db: Session = Depends(get_db)):
    return db.query(models.Expense).all()


# Filter by Category
@app.get("/expenses/category/{category}")
def get_by_category(category: str, db: Session = Depends(get_db)):
    return db.query(models.Expense).filter(models.Expense.category == category).all()


# Delete Expense
@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int, db: Session = Depends(get_db)):
    expense = db.query(models.Expense).filter(models.Expense.id == expense_id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    db.delete(expense)
    db.commit()
    return {"message": "Deleted successfully"}


# Monthly Summary
@app.get("/summary/")
def monthly_summary(db: Session = Depends(get_db)):
    expenses = db.query(models.Expense).all()
    total = sum(exp.amount for exp in expenses)
    return {"total_spent": total}