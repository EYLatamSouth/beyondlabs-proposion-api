import logging
from fastapi import FastAPI, File, UploadFile, Query
import uvicorn

from api.config import SETTINGS
from crewai_app.orchestrator import run_crew_pipeline
from crewai_app.manager import AgentManager

app = FastAPI(title="MyProject - Orquestração Linear ou Manager + LLM")

logging.basicConfig(level=logging.INFO)

@app.get("/")
def read_root():
    return {"message": "Bem-vindo ao projeto com LLM Manager e duas abordagens de orquestração."}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    mode: str = Query("linear", description="Escolha 'linear' ou 'manager'.")
):
    if not file:
        return {"status": "error", "details": "Nenhum arquivo enviado."}

    file_content = await file.read()
    filename = file.filename

    if mode == "manager":
        # Abordagem dinâmica
        manager = AgentManager(SETTINGS)
        result = manager.run_dynamic_pipeline(file_content, filename)
    else:
        # Abordagem linear fixa
        result = run_crew_pipeline(file_content, filename, SETTINGS)

    return result

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
