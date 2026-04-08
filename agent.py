import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import initialize_agent, Tool, AgentType
import datetime

# ---------------------------
# LOAD ENV
# ---------------------------
load_dotenv(dotenv_path=".env")
api_key = os.getenv("GROQ_API_KEY")

# ---------------------------
# DEFINE TOOLS
# ---------------------------

def compute_average(text):
    nums = [int(w) for w in text.split() if w.isdigit()]
    if not nums:
        return "No numbers found"
    return str(sum(nums) / len(nums))


def summarize_result(text):
    return "Summary: " + text


def greeting(text):
    return "Hello! 👋"


def get_date(text):
    return str(datetime.datetime.now().date())


# ---------------------------
# TOOL LIST
# ---------------------------
tools = [
    Tool(
        name="Average Calculator",
        func=compute_average,
        description="Use this to compute average of numbers in a sentence"
    ),
    Tool(
        name="Summarizer",
        func=summarize_result,
        description="Use this to summarize results"
    ),
    Tool(
        name="Greeting",
        func=greeting,
        description="Use this when user greets like hello or hi"
    ),
    Tool(
        name="Date",
        func=get_date,
        description="Use this to get current date"
    )
]

# ---------------------------
# LLM (Groq)
# ---------------------------
llm = ChatGroq(
    groq_api_key=api_key,
    model_name="llama-3.1-8b-instant"
)

# ---------------------------
# AGENT (FIXED CONFIG)
# ---------------------------
agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=3   # 🔥 prevents infinite loop
)

# ---------------------------
# RUN LOOP
# ---------------------------
def run_agent():

    print("LangChain Multi-Step Agent Started (type 'exit' to quit)\n")

    while True:
        query = input("Enter command: ")

        if query.lower() == "exit":
            print("Goodbye!")
            break

        try:
            response = agent.run(query)
            print("Final Output:", response)
        except Exception as e:
            print("Error:", e)


# ---------------------------
# START
# ---------------------------
run_agent()