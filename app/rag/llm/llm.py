from llama_index.llms.groq import Groq
from core.config import GROQ_API_KEY, GROQ_MODEL
from core.prompts import SYSTEM_PROMPT


def get_llm():
    return Groq(
        api_key=GROQ_API_KEY,
        model=GROQ_MODEL,
        system_prompt=SYSTEM_PROMPT,
        temperature=0.3,    
        max_tokens=512
    )
