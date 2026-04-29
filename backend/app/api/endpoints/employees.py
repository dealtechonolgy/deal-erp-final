from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from pydantic import BaseModel
from uuid import uuid4
from ...core.database import get_db
from .auth import get_current_tenant

router = APIRouter(prefix="/employees", tags=["Employees"])

class EmployeeCreate(BaseModel):
    name: str
    position: str = None
    basic_salary: float = 0

@router.get("/")
async def get_employees(current: dict = Depends(get_current_tenant), db: Session = Depends(get_db)):
    result = db.execute(
        text("SELECT * FROM employees WHERE tenant_id = :tenant_id ORDER BY created_at DESC"),
        {"tenant_id": current["tenant_id"]}
    )
    return result.fetchall()

@router.post("/")
async def create_employee(employee: EmployeeCreate, current: dict = Depends(get_current_tenant), db: Session = Depends(get_db)):
    employee_id = uuid4()
    employee_code = f"EMP{str(employee_id)[:8]}"
    db.execute(
        text("""
            INSERT INTO employees (id, employee_code, name, position, basic_salary, tenant_id, created_at)
            VALUES (:id, :code, :name, :position, :salary, :tenant_id, NOW())
        """),
        {"id": employee_id, "code": employee_code, "tenant_id": current["tenant_id"], **employee.dict()}
    )
    db.commit()
    return {"id": employee_id, "employee_code": employee_code, **employee.dict()}
