from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Initialize ChatGroq model
model = ChatGroq(model="llama-3.3-70b-versatile", api_key=api_key)

def get_interview_tips(job_role):
    """Generate interview tips, expected questions, and behavioral guidance for a given role."""
    prompt = f"""
    Provide detailed interview preparation guidance for the role of {job_role}.
    Include:
    - Best practices on how to behave and answer questions.
    - Technical questions relevant to {job_role}.
    - Behavioral questions that HRs commonly ask in any interview process.
    """
    
    try:
        result = model.invoke(prompt)
        return result.content
    except Exception as e:
        return f"Error generating interview tips: {e}"
    
if __name__ == "__main__":
    job_role = input("Enter the Job Role (e.g., Frontend Developer, Data Scientist): ")
    tips = get_interview_tips(job_role)
    print("\nInterview Preparation Guide:\n")
    print(tips)