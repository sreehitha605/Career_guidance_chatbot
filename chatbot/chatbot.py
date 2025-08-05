from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(
    model = "llama-3.3-70b-versatile"
)

text = []
while True:
    prompt = input("Chatbot : ")
    text.append(prompt)
    if prompt == "exit":
        print("Thank you")
        break
    
    else:
        result = model.invoke(text)
        print(f"AI : {result.content}")
        text.append(result.content)