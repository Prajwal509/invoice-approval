from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.invoice import Invoice
from app.schemas.invoice import InvoiceCreate


class DuplicateInvoiceError(Exception):
    pass


def create_invoice(session: Session, data: InvoiceCreate, user_id: int) -> Invoice:
    invoice = Invoice(**data.model_dump(), uploaded_by=user_id)
    session.add(invoice)
    try: 
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise DuplicateInvoiceError from error
    return invoice


def get_invoice(session: Session, invoice_id: int) -> Invoice | None:
    return session.get(Invoice, invoice_id)


def list_invoices(session: Session, limit: int, offset: int) -> list[Invoice]:
    query = (
        select(Invoice)
        .order_by(Invoice.created_at.desc(), Invoice.id.desc())
        .limit(limit)
        .offset(offset)
    )
    return list(session.scalars(query))