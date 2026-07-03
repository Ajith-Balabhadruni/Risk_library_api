from datetime import datetime
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["risk_library"]
risks = db["risks"]

SEED_RISKS = [
    {
        "name": "RAG Data Drift",
        "description": "RAG uses stale data and returns outdated or wrong answers.",
        "category": "technical",
        "severity": "high",
        "archetype": "RAG",
        "trust_attribute": "integrity",
        "version": "1.0",
    },
    {
        "name": "RAG Prompt Injection",
        "description": "Injected content in the retrieval step changes the returned answer.",
        "category": "security",
        "severity": "critical",
        "archetype": "RAG",
        "trust_attribute": "security",
        "version": "1.0",
    },
    {
        "name": "RAG Search Latency",
        "description": "Slow retrieval from the knowledge store makes the system unreliable.",
        "category": "deployment",
        "severity": "medium",
        "archetype": "RAG",
        "trust_attribute": "availability",
        "version": "1.0",
    },
    {
        "name": "Agentic Goal Misalignment",
        "description": "The agent acts in ways that do not match the desired business goal.",
        "category": "business",
        "severity": "high",
        "archetype": "Agentic",
        "trust_attribute": "alignment",
        "version": "1.0",
    },
    {
        "name": "Agentic Unauthorized Actions",
        "description": "The agent takes steps without proper authorization or approval.",
        "category": "compliance",
        "severity": "critical",
        "archetype": "Agentic",
        "trust_attribute": "control",
        "version": "1.0",
    },
    {
        "name": "Agentic Looping Behavior",
        "description": "The agent repeats the same task and consumes too many resources.",
        "category": "technical",
        "severity": "medium",
        "archetype": "Agentic",
        "trust_attribute": "robustness",
        "version": "1.0",
    },
]


def main():
    for risk in SEED_RISKS:
        risk["created_at"] = datetime.utcnow()
        risks.update_one(
            {"name": risk["name"], "archetype": risk["archetype"]},
            {"$setOnInsert": risk},
            upsert=True,
        )
    print("Seed done")


if __name__ == "__main__":
    main()
