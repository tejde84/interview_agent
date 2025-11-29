# app/core/parsers.py
import json
from typing import Dict, Any

def safe_json(text: str) -> Dict[str, Any]:
    try:
        return json.loads(text)
    except Exception:
        return {"raw": text, "parse_error": True}