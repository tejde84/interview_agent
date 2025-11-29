import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import streamlit as st
import yaml, json
from app.core.settings import Settings
from app.core.llm_adapter import LLMAdapter
from app.core.memory import Transcript
from app.core.interviewer import Interviewer
from app.core.exporters import export_json

st.set_page_config(page_title="Interview Agent", layout="wide")

# Sidebar setup
st.sidebar.title("Interview Setup ⚙️")
role_file = st.sidebar.selectbox("Role Config", [
    "app/config/roles/software_engineer.yaml",
    "app/config/roles/product_manager.yaml",
    "app/config/roles/behavioral_general.yaml"
])
template_file = st.sidebar.selectbox("Interview Template", [
    "app/config/interview_templates/technical_round.yaml",
    "app/config/interview_templates/behavioral_round.yaml"
])
candidate_name = st.sidebar.text_input("Candidate Name", "Alex Kim")
years_exp = st.sidebar.number_input("Years of Experience", 0, 40, 5)
skills = st.sidebar.text_area("Skills (comma-separated)", "Python, APIs, SQL")

st.title("🎤 Interview Agent Dashboard")

if st.sidebar.button("Run Interview"):
    role_cfg = yaml.safe_load(open(role_file))
    template = yaml.safe_load(open(template_file))
    candidate = {
        "name": candidate_name,
        "email": "alex@example.com",
        "years_experience": int(years_exp),
        "skills": [s.strip() for s in skills.split(",") if s.strip()]
    }

    # Minimal rubrics loader
    rubrics = yaml.safe_load(open("app/config/rubricse.yml"))
    settings = Settings()
    llm = LLMAdapter(settings)  # Mock adapter for demo
    transcript = Transcript()
    interviewer = Interviewer(llm, role_cfg, template, rubrics, transcript)
    results = interviewer.conduct(candidate)

    # Tabs for navigation
    tabs = st.tabs(["📊 Summary", "📝 Transcript", "✅ Scores", "📈 Analytics"])

    # Summary tab
    with tabs[0]:
        st.metric("Overall Average", results["summary"]["overall_avg"])
        if results["summary"]["recommendation"] == "Proceed to next round":
            st.success(results["summary"]["recommendation"])
        else:
            st.error(results["summary"]["recommendation"])

    # Transcript tab
    with tabs[1]:
        for event in transcript.to_json():
            role = "🧑 Candidate" if event["role"] == "candidate" else "🤖 Agent"
            st.write(f"{role}: {event['content']}")

    # Scores tab
    with tabs[2]:
        for section in results["sections"]:
            st.subheader(section["title"])
            for q in section["questions"]:
                color = "green" if q["score"]["overall"] >= 4 else "orange" if q["score"]["overall"] == 3 else "red"
                with st.expander(q["prompt"]):
                    st.markdown(f"**Answer:** {q['answer']}")
                    st.markdown(f"<span style='color:{color}'>Overall Score: {q['score']['overall']}</span>", unsafe_allow_html=True)
                    for c in q["score"]["criteria"]:
                        st.write(f"- {c['label']}: {c['score']} ({c['rationale']})")

        # Download buttons
        t_path = export_json(transcript.to_json(), settings.export_dir, "transcript")
        s_path = export_json(results, settings.export_dir, "scores")
        st.download_button("⬇️ Download Transcript JSON", data=open(t_path).read(), file_name="transcript.json")
        st.download_button("⬇️ Download Scores JSON", data=open(s_path).read(), file_name="scores.json")

    # Analytics tab
    with tabs[3]:
        # Aggregate scores per criterion
        chart_data = {}
        for section in results["sections"]:
            for q in section["questions"]:
                for c in q["score"]["criteria"]:
                    chart_data[c["label"]] = chart_data.get(c["label"], 0) + c["score"]

        st.bar_chart(chart_data)