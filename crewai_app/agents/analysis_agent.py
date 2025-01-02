# file: crewai_app/agents/analysis_agent.py

import logging
from crewai_app.base_prompt_agent import BasePromptAgent

class AnalysisAgent(BasePromptAgent):
    """
    Agente que analisa o texto, identificando requisitos importantes.
    Pode (opcionalmente) chamar LLM para extrair leis, datas, etc.
    """

    def __init__(self, name="AnalysisAgent"):
        super().__init__(
            name=name,
            role="system",
            goal="Analisar o texto e identificar requisitos importantes.",
            backstory="Analisador especializado em RFPs.",
            constraints="Não invente dados não presentes no texto."
        )
        self.logger = logging.getLogger(name)

    def run(self, context, *args, **kwargs):
        parsed_text = context.get("parsed_text", "")
        if not parsed_text:
            self.logger.warning("[AnalysisAgent] Sem texto para analisar.")
            context["analysis"] = {"error": "Sem texto"}
            return context["analysis"]

        # Exemplo: Análise simples "mockada"
        analysis = {
            "keywords": ["IA", "RFP"],
            "requirements": ["Prazo X", "Entrega Y"]
        }
        context["analysis"] = analysis

        self.logger.info("[AnalysisAgent] Análise concluída.")
        return analysis
