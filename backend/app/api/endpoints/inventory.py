from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from pydantic import BaseModel
from ...core.database import get_db
from .auth import get_current_tenant

router = APIRouter(prefix="/inventory", tags=["Inventory"])

class TransferStock(BaseModel):
    product_id: str
    from_warehouse: str
    to_warehouse: str
    quantity: float

@router.post("/transfer")
async def transfer_stock(transfer: TransferStock, current: dict = Depends(get_current_tenant), db: Session = Depends(get_db)):
    tenant_id = current["tenant_id"]
    
    # Update from warehouse
    db.execute(
        text("UPDATE product_warehouse SET quantity = quantity - :qty WHERE product_id = :product_id AND warehouse_id = :from_wh AND tenant_id = :tenant_id"),
        {"qty": transfer.quantity, "product_id": transfer.product_id, "from_wh": transfer.from_warehouse, "tenant_id": tenant_id}
    )
    
    # Update to warehouse
    db.execute(
        text("""
            INSERT INTO product_warehouse (product_id, warehouse_id, quantity, tenant_id) 
            VALUES (:product_id, :to_wh, :qty, :tenant_id)
            ON CONFLICT (product_id, warehouse_id, tenant_id) 
            DO UPDATE SET quantity = product_warehouse.quantity + :qty
        """),
        {"product_id": transfer.product_id, "to_wh": transfer.to_warehouse, "qty": transfer.quantity, "tenant_id": tenant_id}
    )
    
    db.commit()
    return {"message": "Stock transferred successfully"}
