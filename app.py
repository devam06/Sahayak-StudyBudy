
import os
import streamlit as st
from src.utils import detect_language_name, clamp_chars
from src.prompts import build_system_prompt, build_user_prompt
from src.llm import GeminiLLM, HFTextGenLLM

st.set_page_config(page_title="Sahayak • Study Buddy", page_icon="📚", layout="wide")

st.title("📚 Sahayak — Multilingual Study Buddy")
st.caption("Summarize, generate Q&A and flashcards in the **same language as your input**.")

with st.sidebar:
    st.header("⚙️ Settings")
    provider = st.selectbox("Model provider", ["Gemini (default)", "Hugging Face (open‑source)"])
    if provider == "Gemini (default)":
        model_name = st.text_input("Gemini model", value="gemini-1.5-flash")
        api_key = st.secrets.get("api_keys", {}).get("GOOGLE_API_KEY", os.getenv("GOOGLE_API_KEY", ""))
        if not api_key:
            st.warning("Set GOOGLE_API_KEY in .streamlit/secrets.toml or env var to use Gemini.")
    else:
        model_name = st.text_input("HF model id (open-source)", value="google/gemma-2-2b-it")
        api_key = st.secrets.get("api_keys", {}).get("HF_TOKEN", os.getenv("HF_TOKEN", ""))
        if not api_key:
            st.info("Optional but recommended: set HF_TOKEN in secrets for higher rate limits.")

    st.subheader("Outputs")
    want_summary = st.checkbox("Summary", value=True)
    want_notes = st.checkbox("Key Notes", value=True)
    want_qa = st.checkbox("Q&A (5–10 pairs)", value=True)
    want_flash = st.checkbox("Flashcards (10)", value=False)
    want_mcq = st.checkbox("MCQs (5)", value=False)

    st.subheader("Advanced")
    max_chars = st.slider("Max characters from input", 500, 20000, 7000, 250)
    reading_level = st.selectbox("Explanation level", ["neutral", "school", "undergrad", "expert"])

st.markdown("### Paste study text")
sample = ("भारत एक संघात्मक गणराज्य है। भारत की शासन व्यवस्था में विधानमंडल, कार्यपालिका और न्यायपालिका "
          "तीन प्रमुख अंग हैं। संविधान देश का सर्वोच्च विधिक दस्तावेज़ है।")
study_text = st.text_area("Input (any language)", value=sample, height=220, help="Paste notes, textbook paragraphs, or lecture text here.")

col1, col2, col3 = st.columns([1,1,1])
with col1:
    auto_lang = st.checkbox("Auto-detect language", value=True)
with col2:
    override_lang = st.text_input("Language override (optional, e.g., Hindi, English, Telugu)", value="")
with col3:
    char_count = len(study_text)
    st.metric("Characters", char_count)

if st.button("✍️ Generate study pack", type="primary", use_container_width=True):
    if not study_text.strip():
        st.error("Please paste some study text.")
        st.stop()

    text = clamp_chars(study_text, max_chars)
    lang_name = override_lang.strip() or (detect_language_name(text) if auto_lang else "same-as-input")
    st.write(f"**Detected/target language:** {lang_name}")

    tasks = {
        "summary": want_summary,
        "notes": want_notes,
        "qa": want_qa,
        "flash": want_flash,
        "mcq": want_mcq
    }
    if not any(tasks.values()):
        st.warning("Select at least one output type in the sidebar.")
        st.stop()

    system_prompt = build_system_prompt(lang_name)
    user_prompt = build_user_prompt(text, lang_name, tasks, reading_level)

    with st.spinner("Thinking..."):
        try:
            if provider == "Gemini (default)":
                llm = GeminiLLM(api_key=api_key, model=model_name)
            else:
                llm = HFTextGenLLM(api_key=api_key, model=model_name)
            output = llm.generate(system_prompt=system_prompt, user_prompt=user_prompt)
        except Exception as e:
            st.exception(e)
            st.stop()

    st.markdown("---")
    st.subheader("📦 Study Pack")
    st.markdown(output)
    st.success("Done! Scroll up/down to read, or copy to your notes.")
else:
    st.info("Tip: Toggle outputs in the sidebar • Auto-detects language • Works with Gemini now, Hugging Face later.")
    st.info("Created by Devam :) ")