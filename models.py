from pydantic import BaseModel
from typing import Dict, List

# --- Tool Information Schema ---
class ToolInfo(BaseModel):
    name: str
    description: str
    input_schema: Dict
    output_schema: Dict

class DiscoveryResponse(BaseModel):
    tools: List[ToolInfo]

# --- Example Tool Request/Response Schema ---
class TimeRequest(BaseModel):
    user: str

class TimeResponse(BaseModel):
    message: str
