import streamlit as st
from google import genai
from pypdf import PdfReader
import json

API_KEY = st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=API_KEY)

def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def generate_summary(text):
    prompt = f"Summarize the following study notes into clear, easy-to-understand bullet points with key definitions for exam revision:\n\n{text[:15000]}"
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text

def ask_doubt(text, question):
    prompt = f"Based on these study notes, answer the student's question clearly with examples:\n\nNotes:\n{text[:15000]}\n\nQuestion: {question}"
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text

def generate_interactive_quiz(text):
    prompt = f"""Create 5 Multiple Choice Questions based on these notes.
    Return ONLY a valid JSON array with no markdown formatting. Format:
    [
      {{
        "question": "Question text?",
        "options": ["Option A", "Option B", "Option C", "Option D"],
        "answer": "Option A",
        "explanation": "Short reason why this is correct"
      }}
    ]
    Notes:\n{text[:15000]}"""
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    clean_json = response.text.replace("```json", "").replace("```", "").strip()
    return json.loads(clean_json)

def generate_study_plan(subjects, exam_date, hours):
    prompt = f"""Create a practical, day-by-day study timetable table for a student preparing for exams.
    Subjects/Topics: {subjects}
    Exam Date: {exam_date}
    Daily Study Hours Available: {hours} hours
    Include revision and break tips."""
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text
