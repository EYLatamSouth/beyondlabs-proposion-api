import pytest
from crewai_orchestration.orchestrator import CrewAIOrchestrator
from api.config import SETTINGS

def test_orchestrator_minimal():
    orchestrator = CrewAIOrchestrator(config=SETTINGS)
    fake_content = b"Teste de PDF"
    result = orchestrator.process_document_pipeline(fake_content, "fake.pdf")
    assert "status" in result
    # Pode verificar "proposal_text", "analysis", etc.
