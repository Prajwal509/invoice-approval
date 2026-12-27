from fastapi import FastAPI
from app.api import health, invoices, users

app = FastAPI()
app.include_router(health.router)
app.include_router(invoices.router)
app.include_router(users.router)