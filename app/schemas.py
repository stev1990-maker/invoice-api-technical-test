from datetime import date, datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class InvoiceCreate(BaseModel):
    invoice_number: str = Field(..., min_length=3, max_length=50, examples=["INV-2026-0001"])
    client_name: str = Field(..., min_length=2, max_length=150, examples=["Banco Ejemplo S.A."])
    client_document: str | None = Field(None, max_length=50, examples=["900123456-7"])
    issue_date: date
    due_date: date
    currency: str = Field(default="COP", min_length=3, max_length=3, examples=["COP"])
    subtotal: Decimal = Field(..., gt=0, examples=[1000000])
    tax: Decimal = Field(default=0, ge=0, examples=[190000])
    status: str = Field(default="registered", max_length=30, examples=["registered"])

    @field_validator("currency")
    @classmethod
    def normalize_currency(cls, value: str) -> str:
        return value.upper()

    @field_validator("invoice_number", "client_name", "status")
    @classmethod
    def strip_text(cls, value: str) -> str:
        return value.strip()

    @model_validator(mode="after")
    def validate_dates(self):
        if self.due_date < self.issue_date:
            raise ValueError("due_date cannot be earlier than issue_date")
        return self


class InvoiceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    invoice_number: str
    client_name: str
    client_document: str | None
    issue_date: date
    due_date: date
    currency: str
    subtotal: Decimal
    tax: Decimal
    total: Decimal
    status: str
    created_at: datetime
