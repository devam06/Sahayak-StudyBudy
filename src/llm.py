
import os
from typing import Optional

# ---- Gemini ----
class GeminiLLM:
    def __init__(self, api_key: str, model: str = "gemini-1.5-flash"):
        import google.generativeai as genai
        if not api_key:
            raise ValueError("GOOGLE_API_KEY is missing.")
        genai.configure(api_key=api_key)
        self.model_name = model
        self._genai = genai

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        model = self._genai.GenerativeModel(model_name=self.model_name, system_instruction=system_prompt)
        gen_cfg = self._genai.types.GenerationConfig(
            temperature=0.4,
            top_p=0.9,
            max_output_tokens=4096,
        )
        resp = model.generate_content(user_prompt, generation_config=gen_cfg)
        return getattr(resp, "text", "").strip() or "⚠️ No text returned by model."

# ---- Hugging Face Inference (open-source) ----
class HFTextGenLLM:
    def __init__(self, api_key: Optional[str], model: str = "google/gemma-2-2b-it"):
        from huggingface_hub import InferenceClient
        # token is optional for low-rate serverless usage; recommended for reliability
        self.client = InferenceClient(model=model, token=api_key)
        self.model = model

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        # Simple "system + user" concat since serverless text-generation uses a single prompt
        prompt = f"<<SYS>> {system_prompt}\n<</SYS>>\n\n{user_prompt}\n"
        # Stream to avoid large latency spikes on serverless; then join
        chunks = self.client.text_generation(
            prompt,
            max_new_tokens=1200,
            temperature=0.4,
            top_p=0.9,
            repetition_penalty=1.05,
            do_sample=True,
            stream=True,
            return_full_text=False,
        )
        out = []
        for c in chunks:
            out.append(c)
        return "".join(out).strip()
