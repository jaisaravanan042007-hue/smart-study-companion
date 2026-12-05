import streamlit as st
from ai_backend import extract_text_from_pdf, generate_summary, ask_doubt, generate_quiz

st.set_page_config(page_title="Smart Study Companion", page_icon="🎓", layout="wide")

st.title("🎓 AI-Powered Smart Study Companion")
st.write("Upload your study notes (PDF) to get instant summaries, doubt clearing, and practice quizzes!")

with st.sidebar:
    st.header("📂 Upload Notes")
    uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])
    
    st.markdown("---")
    st.header("📅 Quick Study Planner")
    exam_date = st.date_input("Select Exam Date")
    hours = st.slider("Daily Study Hours", 1, 10, 3)
    if exam_date:
        st.success(f"Target: {hours} hrs/day until {exam_date}")

if uploaded_file is not None:
    with st.spinner("Reading your PDF..."):
        notes_text = extract_text_from_pdf(uploaded_file)
    
    st.success("PDF Loaded Successfully!")
    
    tab1, tab2, tab3 = st.tabs(["📝 Smart Summary", "💬 Ask Doubts", "🧠 Practice Quiz"])
    
    with tab1:
        st.subheader("Key Revision Notes")
        if st.button("Generate Summary"):
            with st.spinner("AI is summarizing..."):
                summary = generate_summary(notes_text)
                st.markdown(summary)
                
    with tab2:
        st.subheader("AI Tutor - Ask Anything from Notes")
        user_question = st.text_input("Type your doubt here:")
        if st.button("Get Answer") and user_question:
            with st.spinner("Thinking..."):
                answer = ask_doubt(notes_text, user_question)
                st.markdown(answer)
                
    with tab3:
        st.subheader("Test Your Knowledge")
        if st.button("Generate 5 MCQs"):
            with st.spinner("Creating quiz..."):
                quiz = generate_quiz(notes_text)
                st.markdown(quiz)
else:
    st.info("👈 Start panna left sidebar-la oru PDF notes upload pannunga!")