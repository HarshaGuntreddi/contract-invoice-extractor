import re
from typing import Dict, Any

from extraction_schemas import InvoiceFields, ContractFields


def clean_invoice(raw: Dict[str, Any]) -> Dict[str, Any]:
    data = InvoiceFields(**raw).dict()
    if data.get("currency") is None and data.get("total_amount"):
        if "₹" in str(raw.get("total_amount", "")):
            data["currency"] = "INR"
        elif "$" in str(raw.get("total_amount", "")):
            data["currency"] = "USD"
    return data


def clean_contract(raw: Dict[str, Any]) -> Dict[str, Any]:
    data = ContractFields(**raw).dict()

    txt = " ".join(str(v) for v in raw.values() if isinstance(v, str)).lower()

    if not data.get("jurisdiction"):
        if "delhi" in txt:
            data["jurisdiction"] = "Delhi"
        elif "mumbai" in txt:
            data["jurisdiction"] = "Mumbai"

    return data


def guess_doc_type(text: str) -> str:
    t = text.lower()
    if "invoice" in t or "tax invoice" in t:
        return "invoice"
    if "agreement" in t or "this contract" in t or "party a" in t:
        return "contract"
    return "unknown"
