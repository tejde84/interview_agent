# app/core/types.py
from typing import List, Dict, Optional, TypedDict

class CandidateProfile(TypedDict):
    name: str
    email: str
    years_experience: int
    skills: List[str]
    notes: Optional[str]

class Question(TypedDict):
    id: str
    prompt: str
    intent: str
    timebox_sec: int
    followups: List[str]
    rubric_id: str

class RubricCriterion(TypedDict):
    label: str
    description: str
    weight: float
    levels: Dict[str, str]  # e.g., {"1": "poor", "3": "good", "5": "excellent"}

class Rubric(TypedDict):
    id: str
    criteria: List[RubricCriterion]
    scoring_scale: List[int]  # e.g., [1,3,5]