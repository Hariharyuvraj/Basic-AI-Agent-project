from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq

load_dotenv()

# Tool
def calculator(text: str) -> str:
    """Calculate math expressions."""
    try:
        return str(eval(text))
    except:
        return "Invalid calculation"

# Groq Model
model = ChatGroq(
    model="llama-3.3-70b-versatile"
)

# Create Agent
agent = create_agent(
    model=model,
    tools=[calculator],
    system_prompt="You are a helpful AI assistant"
)

# Chat Loop
while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": user_input
                }
            ]
        }
    )

    print("\nAI:", result["messages"][-1].content)