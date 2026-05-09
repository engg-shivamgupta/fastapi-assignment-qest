from crewai import Task,Crew
from .agent_setup import create_dashboard_agent

dashboard_agent = create_dashboard_agent()

def handle_dashboard_query(query: str) -> str:
    task = Task(
        description=query,
        agent=dashboard_agent,
        expected_output="Business insights with relevant metrics and data visualizations"
    )
    crew = Crew(
        agents=[dashboard_agent],
        tasks=[task],
        process="sequential"  
    )

    result = crew.kickoff()
    return result