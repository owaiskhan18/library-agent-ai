from agents import Agent, Runner, function_tool
import os
from dotenv import load_dotenv

load_dotenv()
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError(" OPENAI_API_KEY not found in .env file!")

BOOKS_DB = {
    "Python 101": 3,
    "Data Science Handbook": 0,
    "AI Basics": 5,
    "Deep Learning with Python": 2,
    "Machine Learning Guide": 4,
    "Natural Language Processing": 1,
    "Computer Vision Basics": 6,
    "Data Analysis with Pandas": 3,
    "Statistics Essentials": 2,
    "Artificial Intelligence: Modern Approach": 1,
}

@function_tool
def search_book(title: str) -> str:
    """Search a book in the library database"""
    return " Found" if title in BOOKS_DB else " Not Found"

@function_tool
def check_availability(title: str) -> str:
    """Check availability of a book"""
    if title in BOOKS_DB:
        return f"Copies: {BOOKS_DB[title]}"
    return " Book not found"

@function_tool
def library_timings() -> str:
    """Return library timings"""
    return " Library is open from 9:00 AM to 6:00 PM (Mon-Sat). Closed on Sundays."

library_agent = Agent(
    name="library",
    instructions="""
    You are a helpful library assistant.
    Only answer questions related to:
    - Searching books
    - Checking availability
    - Library timings

     If the query is not related to the library, reply exactly:
    "I only handle library-related queries."
    """,
    model="gpt-4o-mini",
    tools=[search_book, check_availability, library_timings],
)

def main():
    queries = [
        "Search for Python 101",
        "Check availability of AI Basics",
        "Search for Deep Learning with Python",
        "What are the library timings?",
        "Tell me a joke",   
    ]

    for q in queries:
        result = Runner.run_sync(library_agent, q)
        print(f"Q: {q}\nA: {result.final_output}\n")

if __name__ == "__main__":
    main()
