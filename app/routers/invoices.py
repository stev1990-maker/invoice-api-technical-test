from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from ..auth import verify_api_key
from ..database import get_db
from ..schemas import InvoiceCreate, InvoiceResponse
from ..services import create_invoice, get_invoice_by_id, search_invoices_by_client

router = APIRouter(
    prefix="/invoice",
    tags=["Invoices"],
    dependencies=[Depends(verify_api_key)],
)


@router.post("", response_model=InvoiceResponse, status_code=status.HTTP_201_CREATED)
def register_invoice(payload: InvoiceCreate, db: Session = Depends(get_db)):
    """Register a new invoice after validating mandatory business fields."""
    return create_invoice(db, payload)


@router.get("/{invoice_id}", response_model=InvoiceResponse)
def retrieve_invoice(invoice_id: int, db: Session = Depends(get_db)):
    """Return invoice information by internal identifier."""
    return get_invoice_by_id(db, invoice_id)


@router.get("/search/by-client", response_model=list[InvoiceResponse])
def search_invoice_by_client(
    client: str = Query(..., min_length=2, description="Client name or partial client name"),
    db: Session = Depends(get_db),
):
    """Return all invoices associated with a client name or partial match."""
    return search_invoices_by_client(db, client)
