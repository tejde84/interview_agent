# app/core/llm_adapter.py
import random

class LLMAdapter:
    def __init__(self, settings):
        self.settings = settings

    def chat(self, messages):
        # Simulate candidate answers based on the last question
        last_user = messages[-1]["content"]
        if "LRU cache" in last_user:
            return "I'd use a hashmap + doubly linked list. O(1) for get/put."
        elif "API" in last_user:
            return "I’d design with load balancers, object storage, and rate limiting middleware."
        else:
            return "Here’s my structured answer with trade-offs and metrics."

    def score(self, rubric_text, answer_text):
        # Simulate scoring with random but plausible values
        overall = random.choice([1, 3, 5])
        return {
            "overall": overall,
            "criteria": [
                {"label": "Clarity", "score": overall, "rationale": "Answer was clear enough."},
                {"label": "Depth", "score": max(1, overall-1), "rationale": "Some trade-offs mentioned."}
            ],
            "evidence": answer_text[:80] + "..."
        }