def is_happy_path(text: str) -> bool:
    negative_keywords = ["invalid", "error", "fail", "denied"]
    return not any(word in text.lower() for word in negative_keywords)
