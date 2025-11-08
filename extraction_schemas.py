from typing import Optional, List
from pydantic import BaseModel, validator
import re


def _clean_money(v: Optional[str]) -> Optional[str]:
    if not v:
        return v
    s = v.strip()
    s = s.replace(",", "")
    m = re.findall(r"[0-9]+(?:\.[0-9]+)?", s)
    return m[0] if m else v


def _clean_date(v: Optional[str]) -> Optional[str]:
    if not v:
        return v
    return v.strip()


class InvoiceFields(BaseModel):
    invoice_number: Optional[str]
    invoice_date: Optional[str]
    due_date: Optional[str]
    supplier_name: Optional[str]
    supplier_gstin: Optional[str]
    buyer_name: Optional[str]
    buyer_gstin: Optional[str]
    subtotal: Optional[str]
    tax_amount: Optional[str]
    total_amount: Optional[str]
    currency: Optional[str]

    _fix_total = validator(
        "subtotal", "tax_amount", "total_amount", allow_reuse=True
    )(_clean_money)
    _fix_dates = validator(
        "invoice_date", "due_date", allow_reuse=True
    )(_clean_date)


class ContractFields(BaseModel):
    party_a: Optional[str]
    party_b: Optional[str]
    effective_date: Optional[str]
    end_date: Optional[str]
    jurisdiction: Optional[str]
    payment_terms: Optional[str]
    termination_clause: Optional[str]
    auto_renewal: Optional[bool]

    @validator("auto_renewal", pre=True, always=True)
    def normalize_auto_renewal(cls, v):
        if isinstance(v, bool):
            return v
        if not v:
            return None
        s = str(v).lower()
        if "yes" in s or "true" in s or "auto" in s:
            return True
        if "no" in s or "false" in s:
            return False
        return None
