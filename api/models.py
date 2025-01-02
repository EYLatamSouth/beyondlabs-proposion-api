from pydantic import BaseModel
from typing import Optional, Dict

class UploadResponse(BaseModel):
    status: str
    proposal_text: Optional[str] = None
    analysis: Optional[Dict] = None
    validation: Optional[Dict] = None
