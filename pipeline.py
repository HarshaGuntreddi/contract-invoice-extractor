import io
from typing import Dict, Any

from PIL import Image

from config import log
from postprocess import clean_invoice, clean_contract, guess_doc_type
from repair_llm import repair_fields


# placeholders for where you plug your real model inference


def load_image_from_bytes(raw_bytes: bytes) -> Image.Image:
    return Image.open(io.BytesIO(raw_bytes)).convert("RGB")


def run_donut_ocr(img: Image.Image) -> Dict[str, Any]:
    # integrate your fine-tuned donut here
    # return dict of candidate fields from donut
    # for now dummy
    return {}


def run_layoutlm_extraction(img: Image.Image) -> Dict[str, Any]:
    # integrate your fine-tuned layoutlmv3 here
    # for now dummy
    return {}


def merge_predictions(donut_res: Dict[str, Any], layoutlm_res: Dict[str, Any]) -> Dict[str, Any]:
    out = {}
    out.update(donut_res or {})
    for k, v in (layoutlm_res or {}).items():
        if not out.get(k) and v:
            out[k] = v
    return out


def extract_structured(raw_bytes: bytes) -> Dict[str, Any]:
    img = load_image_from_bytes(raw_bytes)

    donut_res = run_donut_ocr(img)
    layoutlm_res = run_layoutlm_extraction(img)

    merged = merge_predictions(donut_res, layoutlm_res)

    plain_text = " ".join(str(v) for v in merged.values() if isinstance(v, str))
    doc_type = guess_doc_type(plain_text)

    if doc_type == "invoice":
        fields = clean_invoice(merged)
    elif doc_type == "contract":
        fields = clean_contract(merged)
    else:
        fields = merged

    fields = repair_fields(doc_type, fields)

    return {
        "doc_type": doc_type,
        "fields": fields,
    }
