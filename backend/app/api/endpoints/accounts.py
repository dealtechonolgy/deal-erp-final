from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from ...core.database import get_db
from .auth import get_current_tenant

router = APIRouter(prefix="/accounts", tags=["Accounts"])

@router.get("/")
async def get_accounts(current: dict = Depends(get_current_tenant), db: Session = Depends(get_db)):
    result = db.execute(
        text("SELECT * FROM accounts WHERE tenant_id = :tenant_id ORDER BY code"),
        {"tenant_id": current["tenant_id"]}
    )
    return result.fetchall()
