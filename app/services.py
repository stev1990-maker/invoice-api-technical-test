from decimal import Decimal
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from .models import Invoice
from .schemas import InvoiceCreate


def create_invoice(db: Session, payload: InvoiceCreate) -> Invoice:
    existing = db.execute(
        select(Invoice).where(Invoice.invoice_number == payload.invoice_number)
    ).scalar_one_or_none()

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Invoice number already exists",
        )

    total = Decimal(payload.subtotal) + Decimal(payload.tax)

    invoice = Invoice(
        invoice_number=payload.invoice_number,
        client_name=payload.client_name,
        client_document=payload.client_document,
        issue_date=payload.issue_date,
        due_date=payload.due_date,
        currency=payload.currency,
        subtotal=payload.subtotal,
        tax=payload.tax,
        total=total,
        status=payload.status,
    )

    db.add(invoice)
    db.commit()
    db.refresh(invoice)
    return invoice


def get_invoice_by_id(db: Session, invoice_id: int) -> Invoice:
    invoice = db.get(Invoice, invoice_id)
    if not invoice:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Invoice not found",
        )
    return invoice


def search_invoices_by_client(db: Session, client: str) -> list[Invoice]:
    normalized_client = client.strip()
    if len(normalized_client) < 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="client query parameter must contain at least 2 characters",
        )

    result = db.execute(
        select(Invoice)
        .where(Invoice.client_name.ilike(f"%{normalized_client}%"))
        .order_by(Invoice.created_at.desc())
    )
    return list(result.scalars().all())
