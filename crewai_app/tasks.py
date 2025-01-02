# file: crewai_app/tasks.py

from crewai import Task
from crewai_app.agents.ingestion_agent import IngestionAgent
from crewai_app.agents.analysis_agent import AnalysisAgent
from crewai_app.agents.content_generation_agent import ContentGenerationAgent
from crewai_app.agents.validation_agent import ValidationAgent

class IngestionTask(Task):
    def __init__(self, agent: IngestionAgent):
        super().__init__(name="IngestionTask", agent=agent)

    def run(self, context, *args, **kwargs):
        return self.agent.run(context, *args, **kwargs)

class AnalysisTask(Task):
    def __init__(self, agent: AnalysisAgent):
        super().__init__(name="AnalysisTask", agent=agent)

    def run(self, context, *args, **kwargs):
        return self.agent.run(context, *args, **kwargs)

class GenerationTask(Task):
    def __init__(self, agent: ContentGenerationAgent):
        super().__init__(name="GenerationTask", agent=agent)

    def run(self, context, *args, **kwargs):
        return self.agent.run(context, *args, **kwargs)

class ValidationTask(Task):
    def __init__(self, agent: ValidationAgent):
        super().__init__(name="ValidationTask", agent=agent)

    def run(self, context, *args, **kwargs):
        return self.agent.run(context, *args, **kwargs)
