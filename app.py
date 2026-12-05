import streamlit as st
from ai_backend import (
    extract_text_from_pdf,
    generate_summary,
    ask_doubt,
    generate_interactive_quiz,
    generate_study_plan,
)

st.set_page_config(page_title="Smart Study Companion", page_icon="🎓", layout="wide")

st.title("🎓 AI-Powered Smart Study Companion")
st.write("Upload your study notes (PDF) to get summaries, doubt clearing, interactive quizzes, and AI study plans!")

# Sidebar
with st.sidebar:
    st.header("📂 1. Upload Study Notes")
    uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])
    
    st.markdown("---")
    st.header("📅 2. AI Study Planner")
    subjects = st.text_area("Enter Subjects / Units", placeholder="e.g., Unit 1: AI Basics, Unit 2: Neural Networks")
    exam_date = st.date_input("Select Exam Date")
    hours = st.slider("Daily Study Hours", 1, 12, 3)
    plan_btn = st.button("Generate AI Timetable")

# Main Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📝 Smart Summary",
    "💬 Ask Doubts",
    "🧠 Interactive Quiz",
    "📅 Study Timetable"
])

if uploaded_file is not None:
    if "notes_text" not in st.session_state or st.session_state.get("file_name") != uploaded_file.name:
        with st.spinner("Reading your PDF..."):
            st.session_state["notes_text"] = extract_text_from_pdf(uploaded_file)
            st.session_state["file_name"] = uploaded_file.name
            st.session_state.pop("quiz_data", None)
            st.session_state.pop("summary_text", None)

    notes_text = st.session_state["notes_text"]

    # Tab 1: Summary + Download
    with tab1:
        st.subheader("Key Revision Notes")
        if st.button("Generate Summary"):
            with st.spinner("AI is summarizing..."):
                st.session_state["summary_text"] = generate_summary(notes_text)
        
        if "summary_text" in st.session_state:
            st.markdown(st.session_state["summary_text"])
            st.download_button(
                label="⬇️ Download Notes (.txt)",
                data=st.session_state["summary_text"],
                file_name="Revision_Notes.txt",
                mime="text/plain"
            )

    # Tab 2: Doubt Solver
    with tab2:
        st.subheader("AI Tutor - Ask Anything from Notes")
        user_question = st.text_input("Type your doubt here:")
        if st.button("Get Answer") and user_question:
            with st.spinner("Thinking..."):
                answer = ask_doubt(notes_text, user_question)
                st.markdown(answer)

    # Tab 3: Interactive Quiz
    with tab3:
        st.subheader("Test Your Knowledge (Interactive MCQs)")
        if st.button("Create New Quiz"):
            with st.spinner("Generating questions..."):
                try:
                    st.session_state["quiz_data"] = generate_interactive_quiz(notes_text)
                except Exception:
                    st.error("Quiz generate pannumbothu chinna error vanthuchu, thirumba click pannunga!")

        if "quiz_data" in st.session_state:
            quiz = st.session_state["quiz_data"]
            user_answers = {}
            for i, q in enumerate(quiz):
                st.markdown(f"**Q{i+1}. {q['question']}**")
                user_answers[i] = st.radio(
                    f"Choose answer for Q{i+1}:",
                    q["options"],
                    key=f"q_{i}",
                    label_visibility="collapsed"
                )
                st.write("")

            if st.button("Submit Quiz & Check Score"):
                score = 0
                for i, q in enumerate(quiz):
                    if user_answers[i] == q["answer"]:
                        score += 1
                        st.success(f"Q{i+1}: Correct! ✅ ({q['explanation']})")
                    else:
                        st.error(f"Q{i+1}: Wrong ❌ | Correct Answer: **{q['answer']}** — {q['explanation']}")
                st.balloons()
                st.metric(label="Your Final Score", value=f"{score} / {len(quiz)}")
else:
    with tab1:
        st.info("👈 Left sidebar-la oru PDF upload pannunga!")
    with tab2:
        st.info("👈 Left sidebar-la oru PDF upload pannunga!")
    with tab3:
        st.info("👈 Left sidebar-la oru PDF upload pannunga!")

# Tab 4: Study Timetable (Works even without PDF!)
with tab4:
    st.subheader("Personalized AI Study Schedule")
    if plan_btn:
        if subjects.strip():
            with st.spinner("Creating your personalized timetable..."):
                plan = generate_study_plan(subjects, exam_date, hours)
                st.markdown(plan)
        else:
            st.warning("👈 Left sidebar-la Subjects / Units enter pannitu 'Generate AI Timetable' click pannunga!")
    else:
        st.info("👈 Left sidebar-la unga Subjects & Exam Date koduthu 'Generate AI Timetable' click pannunga!")
