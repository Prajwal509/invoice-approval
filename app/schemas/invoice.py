from typing import Self

from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, model_validator

class InvoiceCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    vendor: str = Field(min_length=1)
    invoice_number: str = Field(min_length=1)
    invoice_date: date
    total_amount: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    currency: str = Field(pattern=r"^[A-Z]{3}$")
    due_date: date | None = None

    @model_validator(mode="after")
    def check_dates(self) -> Self:
        if self.due_date is not None:
            if self.due_date < self.invoice_date: 
                raise ValueError("due date can't be before the invoice date")
        return self

class InvoiceRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    vendor: str
    invoice_number: str
    invoice_date: date
    total_amount: Decimal
    currency: str
    due_date: date | None = None
    status: str
    created_at: datetime