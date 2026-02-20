def safe_filename(name: str) -> str:
    # minimal sanitization
    return name.replace(' ', '_')
