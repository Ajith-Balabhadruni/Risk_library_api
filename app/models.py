from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field

class Category(str, Enum):
    business = "business"
    technical = "technical"
    security = "security"
    compliance = "compliance"
    deployment = "deployment"

class Severity(str, Enum):
    critical = "critical"
    high = "high"
    medium = "medium"
    low = "low"

class RiskBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=120)
    description: str = Field(..., min_length=10, max_length=1000)
    category: Category
    severity: Severity
    archetype: str = Field(..., min_length=3, max_length=60)
    trust_attribute: str = Field(..., min_length=3, max_length=120)
    version: str = Field(..., min_length=1, max_length=30)

class RiskCreate(RiskBase):
    pass

class RiskUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=120)
    description: Optional[str] = Field(None, min_length=10, max_length=1000)
    category: Optional[Category] = None
    severity: Optional[Severity] = None
    archetype: Optional[str] = Field(None, min_length=3, max_length=60)
    trust_attribute: Optional[str] = Field(None, min_length=3, max_length=120)
    version: Optional[str] = Field(None, min_length=1, max_length=30)

class RiskInDB(RiskBase):
    id: str = Field(..., alias="_id")
    created_at: datetime

    class Config:
        allow_population_by_field_name = True
        json_encoders = {
            datetime: lambda dt: dt.isoformat(),
        }

class RiskResponse(RiskInDB):
    pass
