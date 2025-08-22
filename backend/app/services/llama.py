import requests
from ..config import settings

def llama_complete(prompt: str, temperature: float = 0.4, max_tokens: int = 800):
    r = requests.post(
        f"{settings.OLLAMA_HOST}/api/generate",
        json={"model": settings.LLM_MODEL, "prompt": prompt, "options": {"temperature": temperature, "num_predict": max_tokens}},
        timeout=120
    )
    r.raise_for_status()
    # stream aggregation (ollama streams chunks); here assume you aggregate before
    return r.json().get("response", "")
