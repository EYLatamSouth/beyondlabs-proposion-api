# file: crewai_app/orchestrator.py

import datetime
from crewai import Crew, Process
from crewai_app.manager_llm import MyManagerLLM
from crewai_app.agents.ingestion_agent import IngestionAgent
from crewai_app.agents.analysis_agent import AnalysisAgent
from crewai_app.agents.content_generation_agent import ContentGenerationAgent
from crewai_app.agents.validation_agent import ValidationAgent
from crewai_app.tasks import IngestionTask, AnalysisTask, GenerationTask, ValidationTask

def run_crew_pipeline(file_content: bytes, filename: str, config):
    """
    Execução linear fixa: ingestion -> analysis -> generation -> validation,
    usando Azure OpenAI via MyManagerLLM.
    """

    # Instancia o gerenciador LLM para Azure OpenAI
    manager_llm = MyManagerLLM(
        api_key=config.OPENAI_API_KEY,
        api_base=config.AZURE_OPENAI_ENDPOINT,
        azure_deployment_name=config.AZURE_OPENAI_DEPLOYMENT,  # <- nome do deployment no Azure
        api_version="2023-05-15"  # ou outra versão suportada
    )

    # Agents
    ingestion_agent = IngestionAgent()
    analysis_agent = AnalysisAgent()
    generation_agent = ContentGenerationAgent()
    validation_agent = ValidationAgent()

    # Tasks (ordem fixa e linear)
    ingestion_task = IngestionTask(ingestion_agent)
    analysis_task = AnalysisTask(analysis_agent)
    generation_task = GenerationTask(generation_agent)
    validation_task = ValidationTask(validation_agent)

    crew = Crew(
        agents=[
            ingestion_agent,
            analysis_agent,
            generation_agent,
            validation_agent
        ],
        tasks=[
            ingestion_task,
            analysis_task,
            generation_task,
            validation_task
        ],
        manager_llm=manager_llm,
        process=Process.hierarchical,
        verbose=2,
        cash=True,
        full_output=True,
        share_crew=False
    )

    context_initial = {
        "file_content": file_content,
        "filename": filename,
        "azure_search_endpoint": config.AZURE_SEARCH_ENDPOINT,
        "azure_search_key": config.AZURE_SEARCH_KEY,
        "azure_search_index": config.AZURE_SEARCH_INDEX
    }

    # Inicia a execução (kickoff)
    crew.kickoff(context=context_initial)
    final_context = crew.context

    # Extraindo resultados
    validation = final_context.get("validation", {})
    proposal_text = final_context.get("proposal_text", "")

    if validation.get("status") == "APROVADO":
        return {
            "status": "success",
            "proposal_text": proposal_text,
            "analysis": final_context.get("analysis"),
            "validation": validation
        }
    else:
        return {
            "status": "error",
            "proposal_text": proposal_text,
            "analysis": final_context.get("analysis"),
            "validation": validation
        }
