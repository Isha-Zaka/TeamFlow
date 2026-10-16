from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict 


ProjectStatus = Literal["active", "on hold", "completed"]


class ProductCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    
    name: str = Field(min_length=3, max_length=100)
    description: str | None = None
    created_by: int = Field(gt=0)
    

class ProjectUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    
    name: str | None = Field(default=None, min_length=3, max_length=100)
    description: str | None = None
    status: ProjectStatus | None = None
    

class ProjectResponse(BaseModel):
    id: int
    name: str
    description: str
    status: ProjectStatus
    created_by: int
    created_at: datetime
