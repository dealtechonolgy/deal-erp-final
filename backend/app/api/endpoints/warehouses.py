from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from pydantic import BaseModel
from uuid import uuid4
from ...core.database import get_db
from .auth import get_current_tenant

router = APIRouter(prefix="/warehouses", tags=["Warehouses"])

class WarehouseCreate(BaseModel):
    name: str
    location: str = None

@router.get("/")
async def get_warehouses(current: dict = Depends(get_current_tenant), db: Session = Depends(get_db)):
    result = db.execute(
        text("SELECT * FROM warehouses WHERE tenant_id = :tenant_id ORDER BY created_at DESC"),
        {"tenant_id": current["tenant_id"]}
    )
    return result.fetchall()

@router.post("/")
async def create_warehouse(warehouse: WarehouseCreate, current: dict = Depends(get_current_tenant), db: Session = Depends(get_db)):
    warehouse_id = uuid4()
    db.execute(
        text("""
            INSERT INTO warehouses (id, name, location, tenant_id, created_at)
            VALUES (:id, :name, :location, :tenant_id, NOW())
        """),
        {"id": warehouse_id, "tenant_id": current["tenant_id"], **warehouse.dict()}
    )
    db.commit()
    return {"id": warehouse_id, **warehouse.dict()}
