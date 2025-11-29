# tests/test_scoring.py
from app.core.scoring import rubric_to_prompt
def test_rubric_prompt_contains_scale():
    rb = {"id":"x","criteria":[], "scoring_scale":[1,3,5]}
    p = rubric_to_prompt(rb)
    assert "Scale: [1, 3, 5]" in p