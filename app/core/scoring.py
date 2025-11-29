# app/core/scoring.py
from typing import Dict, List
from .parsers import safe_json

def rubric_to_prompt(rubric: Dict) -> str:
    lines = [f"Rubric ID: {rubric['id']}", "Criteria:"]
    for c in rubric["criteria"]:
        lines.append(f"- {c['label']} (w={c['weight']}): {c['description']} | levels: {c['levels']}")
    lines.append(f"Scale: {rubric['scoring_scale']}")
    lines.append("Return JSON: {overall:int, criteria:[{label, score:int, rationale:str}] , evidence:str}")
    return "\n".join(lines)

def score_answer(llm, rubric: Dict, answer: str) -> Dict:
    prompt = rubric_to_prompt(rubric)
    raw = llm.score(prompt, answer)
    data = safe_json(raw) if isinstance(raw, str) else raw
    return data