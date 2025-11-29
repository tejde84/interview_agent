# app/ui/cli.py
import argparse, yaml, json
from app.core.settings import Settings
from app.core.llm_adapter import LLMAdapter
from app.core.memory import Transcript
from app.core.interviewer import Interviewer
from app.core.exporters import export_json

def load_yaml(path):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def load_rubrics():
    # Minimal in-code rubrics; move to YAML for production
    return {
        "rb_sd": {
            "id":"rb_sd",
            "criteria":[
                {"label":"Architecture clarity","description":"Clear components & data flow","weight":0.4,"levels":{"1":"vague","3":"good","5":"excellent"}},
                {"label":"Trade-offs","description":"Addresses consistency, availability, cost","weight":0.3,"levels":{"1":"none","3":"some","5":"deep"}},
                {"label":"Reliability","description":"SLOs, monitoring","weight":0.3,"levels":{"1":"missing","3":"present","5":"robust"}}
            ],
            "scoring_scale":[1,3,5]
        },
        "rb_algo": {
            "id":"rb_algo",
            "criteria":[
                {"label":"DS choice","description":"Correct structure & API","weight":0.5,"levels":{"1":"wrong","3":"ok","5":"optimal"}},
                {"label":"Complexity","description":"Time/space analysis","weight":0.5,"levels":{"1":"missing","3":"correct","5":"insightful"}}
            ],
            "scoring_scale":[1,3,5]
        }
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--role", default="app/config/roles/software_engineer.yaml")
    parser.add_argument("--template", default="app/config/interview_templates/technical_round.yaml")
    parser.add_argument("--candidate", default="app/data/samples/candidate_profile.json")
    args = parser.parse_args()

    role_cfg = load_yaml(args.role)
    template = load_yaml(args.template)
    candidate = json.load(open(args.candidate))
    rubrics = load_rubrics()

    settings = Settings()
    llm = LLMAdapter(settings)  # Plug your model
    transcript = Transcript()
    interviewer = Interviewer(llm, role_cfg, template, rubrics, transcript)

    results = interviewer.conduct(candidate)
    path1 = export_json(transcript.to_json(), settings.export_dir, "transcript")
    path2 = export_json(results, settings.export_dir, "scores")

    print(f"Transcript exported: {path1}")
    print(f"Scores exported: {path2}")

if __name__ == "__main__":
    main()