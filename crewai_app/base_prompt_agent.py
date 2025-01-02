# file: crewai_app/base_prompt_agent.py

from crewai import Agent
import logging
from abc import ABC

class BasePromptAgent(Agent, ABC):
    """
    Classe base para agentes CrewAI com atributos de identificação:
      - role
      - goal
      - backstory
      - constraints

    Herda de Agent (CrewAI) para integrar com tasks/crew, 
    mas adiciona metadados e métodos úteis para criação de prompts.
    """

    def __init__(self, name: str, role: str, goal: str, backstory: str, constraints: str):
        super().__init__(name=name)
        self.logger = logging.getLogger(name)
        
        # Metadados
        self.role = role
        self.goal = goal
        self.backstory = backstory
        self.constraints = constraints

    def build_system_prompt(self) -> str:
        """
        Método opcional para compor um "system prompt" usando as
        informações de role, goal, backstory, constraints.
        """
        prompt = (
            f"ROLE: {self.role}\n"
            f"GOAL: {self.goal}\n"
            f"BACKSTORY: {self.backstory}\n"
            f"CONSTRAINTS: {self.constraints}\n"
        )
        return prompt
