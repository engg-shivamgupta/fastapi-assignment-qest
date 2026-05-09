from crewai import Task,Crew
from .agent_setup import create_support_agent
from dotenv import load_dotenv
load_dotenv()
import os
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
# os.environ["OPENAI_MODEL_NAME"] = "gpt-4-0125-preview"
support_agent = create_support_agent()

def handle_support_query(query: str) -> str:
    task = Task(
        description=query,
        agent=support_agent,
        expected_output="A clear and concise response to the user's inquiry"
    )
    crew = Crew(
        agents=[support_agent],
        tasks=[task],
        process="sequential"  
    )

    result = crew.kickoff()
    return result
