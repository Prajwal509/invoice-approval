from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

class InvoiceCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    vendor: str = Field(min_length=1)
    invoice_number: str = Field(min_length=1)
    invoice_date: date
    total_amount: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    currency: str = Field(pattern=r"^[A-Z]{3}$")
    due_date: date | None = None
