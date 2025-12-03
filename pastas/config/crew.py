from crewai import Crew
from config.agents import document_agent
from config.tasks import extraction_task

def run_crew(text, filename):
    task = extraction_task(document_agent, text, filename)

    crew = Crew(
        agents=[document_agent],
        tasks=[task],
        process="sequential"
    )

    return crew.kickoff()
