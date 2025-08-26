
from langdetect import detect
from typing import Dict

LANG_MAP: Dict[str, str] = {
    "en": "English",
    "hi": "Hindi",
    "bn": "Bengali",
    "te": "Telugu",
    "ta": "Tamil",
    "mr": "Marathi",
    "gu": "Gujarati",
    "pa": "Punjabi",
    "ur": "Urdu",
    "kn": "Kannada",
    "ml": "Malayalam",
    "or": "Odia",
    "as": "Assamese",
    "ne": "Nepali",
}

def detect_language_name(text: str) -> str:
    try:
        code = detect(text)
        return LANG_MAP.get(code, "same-as-input")
    except Exception:
        return "same-as-input"

def clamp_chars(text: str, max_chars: int) -> str:
    if len(text) <= max_chars:
        return text
    return text[:max_chars]
