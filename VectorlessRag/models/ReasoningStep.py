from pydantic import BaseModel

class ReasoningStep(BaseModel):
    step: int
    action: str
    details: str