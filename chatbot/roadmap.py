from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Initialize ChatGroq model
model = ChatGroq(model="llama-3.3-70b-versatile", api_key=api_key)

def generate_roadmap(role):
    """Fetches roadmap details for a given role."""
    prompt = f"""
    Generate a career roadmap for the role of {role}.
    - List required skills along with the estimated duration to learn each (in months).
    - Provide a structured study plan with recommended resources for each skill.
    - Format output in a clean, easy-to-read format.
    """
    response = model.invoke(prompt)
    return response.content

# Get user input from terminal
if __name__ == "__main__":
    role = input("Enter the role (e.g., Data Scientist, Frontend Developer): ")
    print("\nGenerating roadmap... Please wait...\n")
    
    roadmap = generate_roadmap(role)
    print(roadmap)
