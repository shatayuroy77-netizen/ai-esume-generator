import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Read API Key from .env
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Stop if API key is missing
if not GEMINI_API_KEY:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
    # print("API_KEY is missing. Please add it to your .env file.")

if not GEMINI_API_KEY:
    st.error("GEMINI_API_KEY not found. Please check your .env file.")
    st.stop()

# Create Gemini Client
client = genai.Client(api_key=GEMINI_API_KEY)

# -------------------------
# Streamlit UI
# -------------------------

st.title("AI Cover Letter Generator")

job_title = st.text_input("Enter Job Title")

summary = st.text_area("Enter Resume Summary")

if st.button("Generate Cover Letter"):

    if job_title and summary:

        prompt = f"""
Write a professional cover letter for the position of {job_title}.

Use the following resume summary:

{summary}

The cover letter should be professional, concise, and suitable for job applications.
"""

        with st.spinner("Generating Cover Letter..."):
            response = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt
            )

        st.subheader("Generated Cover Letter")
        st.write(response.text)

    else:
        st.warning("Please enter both the Job Title and Resume Summary.")