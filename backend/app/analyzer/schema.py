import uuid

def enforce_finding_schema(f):
    return {
        "id": f.get("id") or f"FND-{uuid.uuid4().hex[:8]}",
        "service": f.get("service") or "unknown",
        "resource": f.get("resource") or "",
        "issue": f.get("issue") or f.get("description") or "",
        "description": f.get("description") or f.get("issue") or "",
        "severity": f.get("severity", "Low"),
        "severity_numeric": f.get("severity_numeric", 1),
        "ml_score": f.get("ml_score", None),
        "compliance": f.get("compliance", [])
    }
