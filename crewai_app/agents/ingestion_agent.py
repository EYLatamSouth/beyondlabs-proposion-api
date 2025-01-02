# file: crewai_app/agents/ingestion_agent.py

import logging
from crewai_app.base_prompt_agent import BasePromptAgent
from azure_search_utils.openai_utils import generate_embeddings
from azure_search_utils.search_utils import upload_document_to_search

class IngestionAgent(BasePromptAgent):
    """
    Agente responsável por receber o arquivo, extrair texto, gerar embeddings
    e opcionalmente armazenar no Azure Search.
    """

    def __init__(self, name="IngestionAgent"):
        super().__init__(
            name=name,
            role="system",
            goal="Receber documentos e preparar seu conteúdo para análise e busca.",
            backstory="Especialista em parsing de PDFs e DOCs; extrai texto e metadados.",
            constraints="Seja preciso, não invente dados fora do texto original."
        )
        self.logger = logging.getLogger(name)

    def run(self, context, *args, **kwargs):
        """
        O CrewAI chama este método ao executar a Task associada a este Agent.
        'context' compartilha dados entre tasks.

        Esperamos que no context tenha:
          - file_content
          - filename
          - azure_search_endpoint (opcional)
          - azure_search_key (opcional)
        """
        file_content = context.get("file_content")
        filename = context.get("filename", "sem_nome")

        if not file_content:
            self.logger.error("Nenhum file_content encontrado no context.")
            return {"status": "error", "details": "file_content ausente"}

        # 1) Extrair texto (super simplificado):
        parsed_text = file_content.decode("utf-8", errors="ignore")

        # 2) Gerar embeddings
        embeddings = generate_embeddings(parsed_text)

        # 3) Opcional: enviar ao Azure Search
        if context.get("azure_search_endpoint") and context.get("azure_search_key"):
            upload_document_to_search(
                search_endpoint=context["azure_search_endpoint"],
                search_key=context["azure_search_key"],
                index_name=context.get("azure_search_index", "my-vector-index"),
                doc_id=filename,
                filename=filename,
                content=parsed_text,
                embeddings=embeddings
            )

        # 4) Salvar no context para agentes seguintes
        context["parsed_text"] = parsed_text

        self.logger.info(f"[IngestionAgent] Arquivo '{filename}' processado.")
        return {"status": "ok", "parsed_text": parsed_text}
