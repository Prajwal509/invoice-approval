from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query
from sqlalchemy.orm import Session

from app.db import get_session
from app.schemas.invoice import InvoiceCreate, InvoiceRead
from app.services.invoices import DuplicateInvoiceError, create_invoice, get_invoice, list_invoices
from app.models.user import User
from app.api.deps import get_current_user

router = APIRouter()

@router.post("/invoices", status_code=201, response_model=InvoiceRead)
def post_invoice(data: InvoiceCreate, session: Session = Depends(get_session), user: User = Depends(get_current_user)):
    try:
        return create_invoice(session, data, user.id)
    except DuplicateInvoiceError:
        raise HTTPException(status_code=409, detail="This invoice already exists")


@router.get("/invoices/{invoice_id}", response_model=InvoiceRead)
def read_invoice(
    invoice_id: Annotated[int, Path(ge=1, le=2147483647)],
    session: Session = Depends(get_session),
    user: User = Depends(get_current_user),
):
    invoice = get_invoice(session, invoice_id, user.id)
    if invoice is None:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return invoice


@router.get("/invoices", response_model=list[InvoiceRead])
def read_invoices(
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
    offset: Annotated[int, Query(ge=0, le=1000000)] = 0,
    session: Session = Depends(get_session),
    user: User = Depends(get_current_user),
):
    return list_invoices(session, limit, offset, user.id)