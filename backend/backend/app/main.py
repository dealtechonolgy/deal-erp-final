from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Deal ERP API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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
    return [
        {"id": "1", "name": "شركة الاتصالات", "phone": "0501111111", "email": "info@comm.sa", "balance": 15000},
        {"id": "2", "name": "مقاولات النيل", "phone": "0502222222", "email": "info@nile.com", "balance": 25000}
    ]

@app.get("/products")
def get_products():
    return [
        {"id": "1", "name": "خدمة استشارية", "price": 1000, "quantity": 100},
        {"id": "2", "name": "برنامج محاسبة", "price": 5000, "quantity": 50}
    ]

@app.get("/invoices")
def get_invoices():
    return []

@app.get("/accounts")
def get_accounts():
    return []

@app.get("/employees")
def get_employees():
    return []

@app.get("/warehouses")
def get_warehouses():
    return []

@app.post("/customers/")
def create_customer(customer: dict):
    return {"id": "3", **customer}

@app.post("/products/")
def create_product(product: dict):
    return {"id": "3", **product}

@app.post("/employees/")
def create_employee(employee: dict):
    return {"id": "3", "employee_code": "EMP003", **employee}
