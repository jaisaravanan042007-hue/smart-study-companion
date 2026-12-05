import streamlit as st
from google import genai
from pypdf import PdfReader

# Streamlit Secrets-la irunthu API key edukkum (Safe for public!)
API_KEY = st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=API_KEY)

def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def generate_summary(text):
    prompt = f"Summarize the following study notes into clear, easy-to-understand bullet points for exam revision:\n\n{text[:15000]}"
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text

def ask_doubt(text, question):
    prompt = f"Based on these study notes, answer the student's question clearly:\n\nNotes:\n{text[:15000]}\n\nQuestion: {question}"
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text

def generate_quiz(text):
    prompt = f"Create 5 Multiple Choice Questions (MCQs) with answers at the bottom based on these notes:\n\n{text[:15000]}"
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text
