
from textwrap import dedent

SUPPORTED_LANG_HINT = "Respond in the **same language as the input**; when unsure, use the detected target language."

def build_system_prompt(target_language_name: str) -> str:
    return dedent(f"""
    You are **Sahayak**, a polite, concise, multilingual study assistant for students in India.
    Goal: create study aids (summary, key notes, Q&A, flashcards, MCQs) **strictly in {target_language_name}**.
    - Always keep the script natural for the language (e.g., Devanagari for Hindi, Telugu script for Telugu).
    - If the input mixes languages, prefer the dominant one. {SUPPORTED_LANG_HINT}
    - Be accurate, neutral, and educational. No hallucinations—if unsure, say so.
    - Use clean Markdown with clear section headings. Avoid emojis.
    - Keep each answer self-contained; do not require the original text to be visible.
    - When generating Q&A or MCQs, cover core facts, definitions, and reasoning.
    """).strip()

def build_user_prompt(study_text: str, lang: str, tasks: dict, reading_level: str) -> str:
    wants = [k for k, v in tasks.items() if v]
    want_str = ", ".join(wants)

    # Provide a reproducible, explicit instruction block
    return dedent(f"""
    TASKS: {want_str}
    LANGUAGE: {lang}
    READING_LEVEL: {reading_level}

    INSTRUCTIONS:
    1) Work ONLY from the provided "STUDY_TEXT".
    2) Output must be in LANGUAGE, using natural script.
    3) Structure as Markdown with these sections in order (include only those requested in TASKS):
       - ## Summary (5–8 bullet points; concise)
       - ## Key Notes (bulleted; facts, dates, formulas)
       - ## Q&A (5–10 pairs; 'Q:'/'A:' format)
       - ## Flashcards (10; 'Term — brief definition')
       - ## MCQs (5; 4 options A–D; show **Answer:** after each)
    4) Keep examples grounded in the text. If text lacks detail for a section, say: "Insufficient detail in source."

    STUDY_TEXT:
    \"\"\"
    {study_text}
    \"\"\"
    """).strip()
