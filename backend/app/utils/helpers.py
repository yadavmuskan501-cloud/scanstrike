from datetime import datetime

def current_timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def severity_to_color(severity: str) -> str:
    return {
        "CRITICAL": "#ff3355",
        "HIGH":     "#ff8c00",
        "MEDIUM":   "#ffd700",
        "LOW":      "#00ff88",
        "INFO":     "#00c8ff"
    }.get(severity.upper(), "#ffffff")

def sanitize_target(target: str) -> str:
    target = target.strip()
    if not target or len(target) > 253:
        raise ValueError("Invalid target")
    return target