# app/core/interviewer.py
from typing import Dict, List
from .prompts import SYSTEM_PROMPT, role_prompt, question_prompt
from .scoring import score_answer

class Interviewer:
    def __init__(self, llm, role_cfg: Dict, template: Dict, rubrics: Dict, transcript):
        self.llm = llm
        self.role_cfg = role_cfg
        self.template = template["interview"]
        self.rubrics = rubrics
        self.transcript = transcript

    def conduct(self, candidate: Dict) -> Dict:
        messages = [{"role":"system","content": SYSTEM_PROMPT},
                    {"role":"system","content": role_prompt(self.role_cfg)}]
        results = {"interview_id": self.template["id"], "sections": [], "summary": {}}

        for section in self.template["sections"]:
            section_result = {"id": section["id"], "title": section["title"], "questions": []}
            for q in section["questions"]:
                q_prompt = question_prompt(q, candidate)
                messages.append({"role":"user","content": q_prompt})
                self.transcript.log("agent", q_prompt, {"question_id": q["id"]})
                answer = self.llm.chat(messages)  # expect candidate answer in demo mode or mocked
                self.transcript.log("candidate", answer, {"question_id": q["id"]})

                # Optional follow-up (could be rule-based if answer too short)
                # messages.append({"role":"assistant","content": "Follow-up: ..."})
                rubric = self.rubrics[q["rubric_id"]]
                scored = score_answer(self.llm, rubric, answer)

                section_result["questions"].append({
                    "id": q["id"], "prompt": q["prompt"],
                    "answer": answer, "score": scored
                })
            results["sections"].append(section_result)

        # Simple summary: average overall
        all_scores = []
        for s in results["sections"]:
            for q in s["questions"]:
                ov = q["score"].get("overall")
                if isinstance(ov, int):
                    all_scores.append(ov)
        results["summary"]["overall_avg"] = sum(all_scores)/len(all_scores) if all_scores else None
        results["summary"]["recommendation"] = "Proceed to next round" if (results["summary"]["overall_avg"] or 0) >= 3 else "Do not proceed"
        return results