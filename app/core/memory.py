# app/core/memory.py
from typing import List, Dict
import time

class Transcript:
    def __init__(self):
        self.events: List[Dict] = []

    def log(self, role: str, content: str, meta: Dict=None):
        self.events.append({
            "ts": time.time(),
            "role": role,
            "content": content,
            "meta": meta or {}
        })

    def to_json(self) -> List[Dict]:
        return self.events