import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import PyPDF2
from docx import Document
import requests

# Load API key
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Initialize LLM model
model = ChatGroq(model="llama-3.3-70b-versatile", api_key=api_key)

def extract_text_from_pdf(pdf_file):
    """Extract text from PDF files."""
    try:
        text = ""
        reader = PyPDF2.PdfReader(pdf_file)
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
        return text if text else "Unable to extract text from PDF."
    except Exception as e:
        return f"Error extracting PDF: {e}"

def extract_text_from_docx(docx_file):
    """Extract text from DOCX files."""
    try:
        doc = Document(docx_file)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text if text else "Unable to extract text from DOCX."
    except Exception as e:
        return f"Error extracting DOCX: {e}"

def get_courses(skill):
    """Generate Coursera and Udemy course search links for a given skill."""
    skill_query = skill.replace(" ", "%20")
    coursera_link = f"https://www.coursera.org/search?query={skill_query}"
    udemy_link = f"https://www.udemy.com/courses/search/?q={skill.replace(' ', '+')}"
    return {"Coursera": coursera_link, "Udemy": udemy_link}

def analyze_technical_skill_gap(role, resume_text):
    """Analyze skill gaps by comparing resume with most popular technical skills for the role."""
    
    extracted_skills_prompt = (
        f"Extract and list only the technical skills from the following resume text, separated by commas:\n\n{resume_text[:1000]}"
    )
    
    missing_skills_prompt = (
        f"List only the most popular technical skills required for a {role} role that are missing from the following resume. "
        "Do not include any extra content, only the skill names separated by commas."
        "\n\nResume Text:\n" + resume_text[:1000]
    )
    
    try:
        # Extract skills from resume
        extracted_result = model.invoke(extracted_skills_prompt)
        extracted_skills = [skill.strip() for skill in extracted_result.content.split(",") if skill.strip()]

        # Find missing skills
        missing_result = model.invoke(missing_skills_prompt)
        missing_skills = [skill.strip() for skill in missing_result.content.split(",") if skill.strip()]
        
        # Get courses for missing skills
        courses = {skill: get_courses(skill) for skill in missing_skills}
        
        return {
            "extracted_skills": extracted_skills,
            "missing_skills": missing_skills,
            "recommended_courses": courses
        }
    
    except Exception as e:
        return {"extracted_skills": [], "missing_skills": [], "recommended_courses": {}, "error": f"Error analyzing skill gap: {e}"}



