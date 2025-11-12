from fastapi import APIRouter

router = APIRouter()

@router.get("/test")
def test():
    return {"message": "Score router working!"}

@router.get("/")
def get_cyber_score():
    # Example dummy data (later this can come from a database)
    data = {
        "company": "Acme Corp",
        "cyber_score": 78,
        "risk_level": "Moderate",
        "last_scan": "2025-11-12",
        "recommendations": [
            "Enable multi-factor authentication",
            "Update firewall rules",
            "Review employee training schedule"
        ]
    }
    return data
