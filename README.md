
# 📚 Sahayak — Multilingual Study Buddy (Streamlit)

Sahayak is a **study-material assistant** that reads your pasted text and produces:
- **Summary**
- **Key notes**
- **Q&A pairs**
- **Flashcards**
- **MCQs**

It always answers in the **same language** as your input (Hindi, Telugu, English, etc.).
By default it uses **Google Gemini**; you can later switch to an **open‑source HF model** (e.g., `google/gemma-2-2b-it`).

---

## 🧰 1) Local setup

```bash
# 1) Clone or unpack this project
cd sahayak

# 2) (Optional) Create a virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 3) Install deps
pip install -r requirements.txt

# 4) Provide API key(s)
# Option A: via environment variable
export GOOGLE_API_KEY="your-key"         # macOS/Linux
setx GOOGLE_API_KEY "your-key"           # Windows (new terminal needed)

# Option B: via Streamlit secrets for local dev
mkdir -p .streamlit
printf "[api_keys]\nGOOGLE_API_KEY = \"your-key\"\n" > .streamlit/secrets.toml

# 5) Run
streamlit run app.py
```

Open the local URL that Streamlit prints (usually `http://localhost:8501`).

**Switch to open‑source later:** In the sidebar choose **Hugging Face (open‑source)**, set a model id (e.g., `google/gemma-2-2b-it`), and (optionally) set `HF_TOKEN` in `.streamlit/secrets.toml`:
```toml
[api_keys]
HF_TOKEN = "hf_..."
```

> Tip: Start with **Gemini `gemini-1.5-flash`** for speed.


## ☁️ 2) Deploy on Streamlit Cloud

1. Push this repo to GitHub (see below).
2. Go to https://share.streamlit.io, click **New app**, and connect your GitHub repo.
3. In **Advanced settings → Secrets**, add:
   ```toml
   [api_keys]
   GOOGLE_API_KEY = "your-key"
   # (optional)
   HF_TOKEN = "hf_..."
   ```
4. Click **Deploy**. Your app URL will be live in ~1–2 minutes.

**Python version**: Streamlit Cloud auto-detects; a recent 3.10–3.12 is fine.


## ⬆️ 3) Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Sahayak study buddy"
git branch -M main
git remote add origin https://github.com/<you>/sahayak.git
git push -u origin main
```


## 🧪 How it works

- **Language detection** via `langdetect`. You can override manually.
- **Prompting**: We build a system + user prompt instructing the model to answer in the detected language, with clean Markdown sections.
- **Providers**:
  - **Gemini (default)** using `google-generativeai`
  - **Hugging Face (open‑source)** using serverless `huggingface_hub.InferenceClient`
- **Safe defaults**: Low temperature, capped output length, graceful error handling.


## 🔄 Swap to a fully open‑source model

Streamlit Cloud cannot host big local LLMs, so use HF serverless with an open‑source model:
- `google/gemma-2-2b-it` (lightweight, multilingual capable)
- `Qwen/Qwen2.5-7B-Instruct` (larger, good reasoning)
- `mistralai/Mistral-7B-Instruct-v0.2` (concise; may require token/endpoint)

Put the chosen id in the sidebar and (optionally) set `HF_TOKEN` in secrets for reliability.

> For stricter "open‑source only" submissions, keep Gemini off and use an HF open‑source model.


## 📎 Notes

- Keep inputs under ~7,000 chars (configurable in sidebar) for fast runs.
- If your input mixes languages, Sahayak picks the dominant language. You can override.
- If a section lacks detail in the source text, the app will say so instead of guessing.


## 📝 License

MIT — do as you please; attribution appreciated.
