import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables from .env file
load_dotenv()

# Configure Gemini API
genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")


def get_suggestions(resume_text, missing_skills):

    prompt = f"""
    Resume:
    {resume_text}

    Missing Skills:
    {missing_skills}

    Give suggestions to improve the resume.
    """

    response = model.generate_content(prompt)

    return response.text