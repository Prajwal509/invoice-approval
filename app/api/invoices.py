from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session

from app.db import get_session
from app.schemas.invoice import InvoiceCreate, InvoiceRead
from app.services.invoices import DuplicateInvoiceError, create_invoice, get_invoice

router = APIRouter()

@router.post("/invoices", status_code=201, response_model=InvoiceRead)
def post_invoice(data: InvoiceCreate, session: Session = Depends(get_session)):
    try:
        return create_invoice(session, data)
    except DuplicateInvoiceError:
        raise HTTPException(status_code=409, detail="This invoice already exists")

@router.get("/invoices/{invoice_id}", response_model=InvoiceRead)
def read_invoice(invoice_id: Annotated[int, Path(ge=1, le=2147483647)], session: Session = Depends(get_session)):
    invoice = get_invoice(session, invoice_id)
    if invoice is None:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return invoice