from crewai import Agent
from config.llm import azure_llm

document_agent = Agent(
    role="Especialista em leitura de documentos técnicos",
    goal="Extrair fornecedor e modelo da máquina com precisão",
    backstory="""
    Você analisa manuais técnicos industriais e identifica informações
    mesmo quando elas estão distribuídas pelo documento.
    """,
    llm=azure_llm,
    verbose=False
)
