from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from ...core.database import get_db
from .auth import get_current_tenant

router = APIRouter(prefix="/reports", tags=["Reports"])

@router.get("/trial-balance")
async def get_trial_balance(current: dict = Depends(get_current_tenant), db: Session = Depends(get_db)):
    result = db.execute(
        text("SELECT code, name, balance FROM accounts WHERE tenant_id = :tenant_id ORDER BY code"),
        {"tenant_id": current["tenant_id"]}
    )
    return result.fetchall()

@router.get("/income-statement")
async def get_income_statement(current: dict = Depends(get_current_tenant), db: Session = Depends(get_db)):
    revenue = db.execute(
        text("SELECT COALESCE(SUM(balance), 0) as total FROM accounts WHERE tenant_id = :tenant_id AND type = 'revenue'"),
        {"tenant_id": current["tenant_id"]}
    ).first()
    
    expense = db.execute(
        text("SELECT COALESCE(SUM(balance), 0) as total FROM accounts WHERE tenant_id = :tenant_id AND type = 'expense'"),
        {"tenant_id": current["tenant_id"]}
    ).first()
    
    return {"revenue": revenue.total, "expense": expense.total, "net_profit": revenue.total - expense.total}

@router.get("/balance-sheet")
async def get_balance_sheet(current: dict = Depends(get_current_tenant), db: Session = Depends(get_db)):
    assets = db.execute(
        text("SELECT COALESCE(SUM(balance), 0) as total FROM accounts WHERE tenant_id = :tenant_id AND type = 'asset'"),
        {"tenant_id": current["tenant_id"]}
    ).first()
    
    liabilities = db.execute(
        text("SELECT COALESCE(SUM(balance), 0) as total FROM accounts WHERE tenant_id = :tenant_id AND type = 'liability'"),
        {"tenant_id": current["tenant_id"]}
    ).first()
    
    equity = db.execute(
        text("SELECT COALESCE(SUM(balance), 0) as total FROM accounts WHERE tenant_id = :tenant_id AND type = 'equity'"),
        {"tenant_id": current["tenant_id"]}
    ).first()
    
    return {"assets": assets.total, "liabilities": liabilities.total, "equity": equity.total}
