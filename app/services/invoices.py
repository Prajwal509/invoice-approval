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
        if error.orig.diag.constraint_name == "invoices_vendor_invoice_number_key":
            raise DuplicateInvoiceError from error
        raise
    return invoice


def get_invoice(session: Session, invoice_id: int, user_id: int) -> Invoice | None:
    return session.scalar(
        select(Invoice).where(Invoice.id == invoice_id, Invoice.uploaded_by == user_id)
    )


def list_invoices(session: Session, limit: int, offset: int, user_id: int) -> list[Invoice]:
    query = (
        select(Invoice)
        .where(Invoice.uploaded_by == user_id)
        .order_by(Invoice.created_at.desc(), Invoice.id.desc())
        .limit(limit)
        .offset(offset)
    )
    return list(session.scalars(query))