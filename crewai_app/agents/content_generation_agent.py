# file: crewai_app/agents/content_generation_agent.py

import logging
from crewai_app.base_prompt_agent import BasePromptAgent

class ContentGenerationAgent(BasePromptAgent):
    """
    Gera rascunhos de proposta com base na análise.
    """

    def __init__(self, name="ContentGenAgent"):
        super().__init__(
            name=name,
            role="system",
            goal="Gerar texto de proposta com base na análise.",
            backstory="Copywriter experiente em documentos de proposta.",
            constraints="Não invente dados fora do que foi analisado. Tom formal."
        )
        self.logger = logging.getLogger(name)

    def run(self, context, *args, **kwargs):
        analysis_data = context.get("analysis", {})
        proposal_text = f"Proposta baseada em: {analysis_data}."

        context["proposal_text"] = proposal_text
        self.logger.info("[ContentGenAgent] Proposta gerada.")
        return proposal_text
