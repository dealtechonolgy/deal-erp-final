from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Deal ERP API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# بيانات مؤقتة
customers_data = [
    {"id": "1", "name": "شركة الاتصالات", "phone": "0501111111", "email": "info@comm.sa", "balance": 15000},
    {"id": "2", "name": "مقاولات النيل", "phone": "0502222222", "email": "info@nile.com", "balance": 25000}
]

products_data = [
    {"id": "1", "name": "خدمة استشارية", "price": 1000, "quantity": 100},
    {"id": "2", "name": "برنامج محاسبة", "price": 5000, "quantity": 50}
]

employees_data = [
    {"id": "1", "employee_code": "EMP001", "name": "أحمد محمد", "position": "مدير عام", "basic_salary": 15000, "status": "active"},
    {"id": "2", "employee_code": "EMP002", "name": "سارة أحمد", "position": "محاسب", "basic_salary": 8000, "status": "active"}
]

warehouses_data = [
    {"id": "1", "code": "WH001", "name": "المستودع الرئيسي", "location": "الرياض"},
    {"id": "2", "code": "WH002", "name": "المستودع الفرعي", "location": "جدة"}
]

accounts_data = [
    {"id": "1", "code": "1000", "name": "الأصول", "type": "asset", "balance": 0},
    {"id": "2", "code": "1100", "name": "النقدية", "type": "asset", "balance": 50000},
    {"id": "3", "code": "2000", "name": "الخصوم", "type": "liability", "balance": 0},
    {"id": "4", "code": "4000", "name": "الإيرادات", "type": "revenue", "balance": 0},
    {"id": "5", "code": "5000", "name": "المصروفات", "type": "expense", "balance": 0}
]

invoices_data = []
attendance_data = []
payroll_data = []

@app.get("/")
def root():
    return {"message": "Deal ERP API is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/auth/login")
def login():
    return {
        "access_token": "demo-token-123",
        "token_type": "bearer",
        "tenant_id": "11111111-1111-1111-1111-111111111111",
        "user_id": "22222222-2222-2222-2222-222222222222",
        "full_name": "Admin User",
        "role": "admin"
    }

@app.get("/customers")
def get_customers():
    return customers_data

@app.post("/customers")
def create_customer(customer: dict):
    new_id = str(len(customers_data) + 1)
    new_customer = {"id": new_id, **customer, "balance": 0}
    customers_data.append(new_customer)
    return new_customer

@app.get("/products")
def get_products():
    return products_data

@app.post("/products")
def create_product(product: dict):
    new_id = str(len(products_data) + 1)
    new_product = {"id": new_id, **product}
    products_data.append(new_product)
    return new_product

@app.get("/employees")
def get_employees():
    return employees_data

@app.post("/employees")
def create_employee(employee: dict):
    new_id = str(len(employees_data) + 1)
    new_employee = {"id": new_id, "employee_code": f"EMP00{new_id}", **employee, "status": "active"}
    employees_data.append(new_employee)
    return new_employee

@app.get("/warehouses")
def get_warehouses():
    return warehouses_data

@app.post("/warehouses")
def create_warehouse(warehouse: dict):
    new_id = str(len(warehouses_data) + 1)
    new_warehouse = {"id": new_id, "code": f"WH00{new_id}", **warehouse}
    warehouses_data.append(new_warehouse)
    return new_warehouse

@app.get("/accounts")
def get_accounts():
    return accounts_data

@app.get("/invoices")
def get_invoices():
    return invoices_data

@app.get("/attendance")
def get_attendance():
    return attendance_data

@app.post("/attendance")
def create_attendance(attendance: dict):
    new_id = str(len(attendance_data) + 1)
    new_attendance = {"id": new_id, **attendance}
    attendance_data.append(new_attendance)
    return new_attendance

@app.get("/payroll")
def get_payroll():
    return payroll_data

@app.post("/payroll")
def create_payroll(payroll: dict):
    new_id = str(len(payroll_data) + 1)
    new_payroll = {"id": new_id, **payroll}
    payroll_data.append(new_payroll)
    return new_payroll
