# app/core/settings.py
from dataclasses import dataclass
from typing import Optional

@dataclass
class Settings:
    model_name: str = "gpt-4o-mini"
    temperature: float = 0.2
    max_tokens: int = 1200
    scoring_temperature: float = 0.0
    export_dir: str = "app/data/exports"
    seed: Optional[int] = 42