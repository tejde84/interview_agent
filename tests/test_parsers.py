# tests/test_parsers.py
from app.core.parsers import safe_json
def test_safe_json_handles_bad_text():
    assert safe_json("not json")["parse_error"] is True