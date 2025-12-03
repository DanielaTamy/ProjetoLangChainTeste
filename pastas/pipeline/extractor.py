from crewai import Agent, Task, Crew
from config.llm import azure_llm
import json
import re

extractor_agent = Agent(
    role="Document Information Extractor",
    goal="Extract supplier name and machine model from technical documents",
    backstory="""
You are a specialist in reading industrial and technical documents.
You are experienced with invoices, manuals, datasheets and contracts.
You know how suppliers and machine models appear under different names.
You always return structured data exactly as requested.
""",
    llm=azure_llm,
    verbose=False
)


extract_task = Task(
    description="""
You will receive a document extracted from a PDF.

Extract the following fields:
- file_name
- supplier_name
- machine_model

Supplier may appear as Fornecedor, Fabricante, Manufacturer, Razão Social, Marca.
Model may appear as Modelo, Model, REF, Tipo, Código, Série.

Infer values if needed.
If not possible, return null.
""",
    expected_output="""
Return ONLY a valid JSON in the format:

{
  "file_name": string,
  "supplier_name": string | null,
  "machine_model": string | null
}

Rules:
- Return ONLY a valid JSON
- Do NOT add explanations
- Do NOT wrap in markdown
""",
    agent=extractor_agent
)

crew = Crew(
    agents=[extractor_agent],
    tasks=[extract_task],
    verbose=False
)


def process_with_crew(file_name: str, text: str) -> dict:
    result = crew.kickoff(
        inputs={
            "file_name": file_name,
            "document_text": text
        }
    )

    raw = result.raw
    match = re.search(r"\{.*\}", raw, re.S)

    if not match:
        raise ValueError("LLM did not return valid JSON")

    return json.loads(match.group())
