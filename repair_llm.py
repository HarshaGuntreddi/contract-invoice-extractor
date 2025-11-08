from typing import Dict, Any

import json
import requests

from config import LLM_API_BASE, LLM_API_KEY, LLM_MODEL_NAME, USE_LLM_REPAIR, log


def repair_fields(doc_type: str, fields: Dict[str, Any]) -> Dict[str, Any]:
    if not USE_LLM_REPAIR:
        return fields

    try:
        prompt = _build_prompt(doc_type, fields)
        patched = _call_llm(prompt)
        if isinstance(patched, dict):
            fields.update(patched)
    except Exception as e:
        log(f"llm repair failed: {e}")
    return fields


def _build_prompt(doc_type: str, fields: Dict[str, Any]) -> str:
    return (
        "you get structured extraction from an OCR pipeline. "
        f"document type: {doc_type}. "
        "fix only obviously broken or missing values using hints in other fields. "
        "answer strict json only. "
        f"input: {json.dumps(fields, ensure_ascii=False)}"
    )


def _call_llm(prompt: str) -> Dict[str, Any]:
    if not (LLM_API_BASE and LLM_API_KEY and LLM_MODEL_NAME):
        return {}

    url = LLM_API_BASE.rstrip("/") + "/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {LLM_API_KEY}",
        "Content-Type": "application/json",
    }
    body = {
        "model": LLM_MODEL_NAME,
        "messages": [
            {"role": "system", "content": "you fix json fields for invoices and contracts"},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.0,
    }
    r = requests.post(url, headers=headers, json=body, timeout=20)
    r.raise_for_status()
    data = r.json()
    content = data["choices"][0]["message"]["content"]
    try:
        return json.loads(content)
    except Exception:
        return {}
