import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.memory import ConversationBufferMemory

# Load API key
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Initialize LLM model
model = ChatGroq(model="llama-3.3-70b-versatile", api_key=api_key)

def get_chatbot_response(user_input, history):
    """Generates a response for career guidance based on user input and conversation history."""
    query = history + f"\nUser: {user_input}"
    
    try:
        result = model.invoke(query)
        return result.content
    except Exception as e:
        return f"Error generating chatbot response: {e}"
