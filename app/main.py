import os
from datetime import datetime
from typing import Optional
from bson import ObjectId
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
from pymongo import MongoClient
from pydantic import BaseModel, Field

client = MongoClient(os.getenv("MONGODB_URI", "mongodb://localhost:27017"))
db = client["risk_library"]
risks = db["risks"]

VALID_CATEGORIES = {"business", "technical", "security", "compliance", "deployment"}
VALID_SEVERITIES = {"critical", "high", "medium", "low"}

class Risk(BaseModel):
    name: str = Field(..., min_length=3)
    description: str = Field(..., min_length=10)
    category: str = Field(..., min_length=3)
    severity: str = Field(..., min_length=3)
    archetype: str = Field(..., min_length=3)
    trust_attribute: str = Field(..., min_length=3)
    version: str = Field(..., min_length=1)

class RiskUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=3)
    description: Optional[str] = Field(None, min_length=10)
    category: Optional[str] = Field(None, min_length=3)
    severity: Optional[str] = Field(None, min_length=3)
    archetype: Optional[str] = Field(None, min_length=3)
    trust_attribute: Optional[str] = Field(None, min_length=3)
    version: Optional[str] = Field(None, min_length=1)

class RiskOut(Risk):
    id: str
    created_at: str

app = FastAPI()
def make_risk(risk):
    return {
        "id": str(risk["_id"]),
        "name": risk["name"],
        "description": risk["description"],
        "category": risk["category"],
        "severity": risk["severity"],
        "archetype": risk["archetype"],
        "trust_attribute": risk["trust_attribute"],
        "version": risk["version"],
        "created_at": risk["created_at"].isoformat(),
    }

def get_object_id(risk_id: str):
    if not ObjectId.is_valid(risk_id):
        raise HTTPException(status_code=400, detail="Invalid risk id")
    return ObjectId(risk_id)

def validate_risk_data(data):
    if "category" in data and data["category"] not in VALID_CATEGORIES:
        raise HTTPException(status_code=400, detail="category must be one of business, technical, security, compliance, deployment")
    if "severity" in data and data["severity"] not in VALID_SEVERITIES:
        raise HTTPException(status_code=400, detail="severity must be one of critical, high, medium, low")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/risks", response_model=RiskOut, status_code=201)
def create_risk(risk: Risk):
    data = risk.dict()
    validate_risk_data(data)
    data["created_at"] = datetime.utcnow()
    result = risks.insert_one(data)
    saved = risks.find_one({"_id": result.inserted_id})
    return make_risk(saved)

@app.get("/risks", response_model=list[RiskOut])
def list_risks():
    items = []
    for risk in risks.find().sort("created_at", -1):
        items.append(make_risk(risk))
    return items

@app.get("/risks/{risk_id}", response_model=RiskOut)
def get_risk(risk_id: str):
    risk = risks.find_one({"_id": get_object_id(risk_id)})
    if not risk:
        raise HTTPException(status_code=404, detail="Risk not found")
    return make_risk(risk)

@app.put("/risks/{risk_id}", response_model=RiskOut)
def update_risk(risk_id: str, update: RiskUpdate):
    data = update.dict(exclude_none=True)
    if not data:
        raise HTTPException(status_code=400, detail="No data to update")
    validate_risk_data(data)
    result = risks.update_one({"_id": get_object_id(risk_id)}, {"$set": data})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Risk not found")
    risk = risks.find_one({"_id": get_object_id(risk_id)})
    return make_risk(risk)

@app.delete("/risks/{risk_id}", status_code=204)
def delete_risk(risk_id: str):
    result = risks.delete_one({"_id": get_object_id(risk_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Risk not found")
    return JSONResponse(status_code=204, content=None)

@app.get("/risks/search", response_model=list[RiskOut])
def search_risks(archetype: Optional[str] = Query(None, min_length=3),severity: Optional[str] = Query(None, min_length=3),):
    if not archetype and not severity:
        raise HTTPException(status_code=400, detail="archetype or severity is required")
    query = {}
    if archetype:
        query["archetype"] = archetype
    if severity:
        query["severity"] = severity
    items = []
    for risk in risks.find(query).sort("created_at", -1):
        items.append(make_risk(risk))
    return items

@app.exception_handler(Exception)
def internal_error(request, exc):
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})
