# file: crewai_app/manager.py

import logging
from crewai import Crew, Process
from crewai_app.manager_llm import MyManagerLLM
from crewai_app.agents.ingestion_agent import IngestionAgent
from crewai_app.agents.analysis_agent import AnalysisAgent
from crewai_app.agents.content_generation_agent import ContentGenerationAgent
from crewai_app.agents.validation_agent import ValidationAgent
from crewai_app.tasks import IngestionTask, AnalysisTask, GenerationTask, ValidationTask

class AgentManager:
    """
    Classe que decide dinamicamente quais agentes/tarefas serão executados.
    """

    def __init__(self, config):
        self.logger = logging.getLogger("AgentManager")
        self.config = config

        # Instancia o gerenciador LLM para Azure OpenAI
        self.manager_llm = MyManagerLLM(
            api_key=config.OPENAI_API_KEY,
            api_base=config.AZURE_OPENAI_ENDPOINT,
            azure_deployment_name=config.AZURE_OPENAI_DEPLOYMENT,  # <- deployment do Azure
            api_version="2023-05-15"
        )

        # Instanciamos todos os agentes que podem ser usados
        self.ingestion_agent = IngestionAgent()
        self.analysis_agent = AnalysisAgent()
        self.generation_agent = ContentGenerationAgent()
        self.validation_agent = ValidationAgent()

    def run_dynamic_pipeline(self, file_content: bytes, filename: str) -> dict:
        """
        Exemplo de lógica condicional: pular analysis se "skip-analysis", etc.
        """
        tasks = []

        # 1) ingestion task sempre
        ingestion_task = IngestionTask(self.ingestion_agent)
        tasks.append(ingestion_task)

        # 2) analysis se não tiver 'skip-analysis'
        if b"skip-analysis" not in file_content:
            tasks.append(AnalysisTask(self.analysis_agent))
        else:
            self.logger.info("Pulando Analysis pois detectamos 'skip-analysis' no arquivo.")

        # 3) generation se não tiver 'skip-generation'
        if b"skip-generation" not in file_content:
            tasks.append(GenerationTask(self.generation_agent))
        else:
            self.logger.info("Pulando Generation pois detectamos 'skip-generation' no arquivo.")

        # 4) validation no final
        tasks.append(ValidationTask(self.validation_agent))

        # Agents usados
        used_agents = [t.agent for t in tasks]

        # Monta Crew
        crew = Crew(
            agents=used_agents,
            tasks=tasks,
            manager_llm=self.manager_llm,
            process=Process.hierarchical,
            verbose=2,
            cash=True,
            share_crew=False,
            full_output=True
        )

        context_initial = {
            "file_content": file_content,
            "filename": filename,
            "azure_search_endpoint": self.config.AZURE_SEARCH_ENDPOINT,
            "azure_search_key": self.config.AZURE_SEARCH_KEY,
            "azure_search_index": self.config.AZURE_SEARCH_INDEX
        }

        crew.kickoff(context=context_initial)
        final_context = crew.context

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
