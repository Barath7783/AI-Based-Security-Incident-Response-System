def severity_rank(severity: str) -> int:
    return {"Low": 1, "Medium": 2, "High": 3, "Critical": 4}.get(severity, 0)
