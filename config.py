
import os
from functools import lru_cache

from dotenv import load_dotenv
from groq import Groq


load_dotenv()


@lru_cache(maxsize=1)
def get_groq_client() -> Groq:

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "Groq API key not found. Please check your .env file."
        )

    return Groq(api_key=api_key)
