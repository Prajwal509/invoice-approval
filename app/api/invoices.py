from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_session
from app.schemas.invoice import InvoiceCreate, InvoiceRead
from app.services.invoices import DuplicateInvoiceError, create_invoice

router = APIRouter()

@router.post("/invoices", status_code=201, response_model=InvoiceRead)
def post_invoice(data: InvoiceCreate, session: Session = Depends(get_session)):
    try:
        return create_invoice(session, data)
    except DuplicateInvoiceError:
        raise HTTPException(status_code=409, detail="This invoice already exists")
