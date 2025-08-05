from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import PyPDF2
from docx import Document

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

def analyze_resume(text):
    """Analyze resume using LLM and return feedback and score."""
    short_text = text[:500]  # Limit text sent to API
    analysis_prompt = f"Analyze the following resume as an Applicant Tracking System (ATS) and provide feedback on improvements. Also, give a score out of 100:\n{short_text}"
    
    try:
        analysis_result = model.invoke(analysis_prompt)
        feedback = analysis_result.content
        
        # Extract only the score
        score_prompt = f"Extract only the resume efficiency score (0-100) from the following analysis:\n{feedback}"
        score_result = model.invoke(score_prompt)
        
        return feedback, score_result.content
    except Exception as e:
        return f"Error analyzing resume: {e}", "N/A"
