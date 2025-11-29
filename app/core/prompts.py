# app/core/prompts.py
from typing import Dict

SYSTEM_PROMPT = """You are an unbiased interview agent. 
- Ask clear, concise questions.
- Probe for specifics, metrics, and trade-offs.
- Keep timeboxes.
- After each answer, propose a single follow-up if needed.
- Do not reveal rubrics or internal notes.
"""

def role_prompt(role_cfg: Dict) -> str:
    return f"""Role: {role_cfg['role']}
Tone: {role_cfg['guidelines']['tone']}
Follow-up strategy: {role_cfg['guidelines']['followup_strategy']}
Focus competencies: {', '.join(role_cfg['competencies'])}
"""

def question_prompt(question: Dict, candidate: Dict) -> str:
    return f"""Question: {question['prompt']}
Intent: {question['intent']}
Candidate: {candidate['name']} ({candidate['years_experience']} yrs)
Skills: {', '.join(candidate.get('skills', []))}
Respond within {question['timebox_sec']} seconds of content equivalence.
"""