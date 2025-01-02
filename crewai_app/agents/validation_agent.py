# file: crewai_app/agents/validation_agent.py

import logging
from crewai_app.base_prompt_agent import BasePromptAgent

class ValidationAgent(BasePromptAgent):
    """
    Verifica se a proposta cumpre formatação e coerência.
    """

    def __init__(self, name="ValidationAgent"):
        super().__init__(
            name=name,
            role="system",
            goal="Validar a proposta quanto a formatação e coerência.",
            backstory="Validador meticuloso.",
            constraints="Retorne 'APROVADO' ou 'REPROVADO'."
        )
        self.logger = logging.getLogger(name)

    def run(self, context, *args, **kwargs):
        proposal_text = context.get("proposal_text", "")
        if len(proposal_text) < 10:
            validation = {"status": "REPROVADO", "justificativa": "Texto muito curto."}
        else:
            validation = {"status": "APROVADO", "justificativa": "Proposta válida."}

        context["validation"] = validation
        self.logger.info("[ValidationAgent] Validação concluída.")
        return validation
