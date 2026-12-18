
import os
from functools import lru_cache

from dotenv import load_dotenv
from groq import Groq
import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError


load_dotenv()


@lru_cache(maxsize=1)
def get_groq_client() -> Groq:

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        try:
            api_key = st.secrets.get("GROQ_API_KEY")
        except StreamlitSecretNotFoundError:
            api_key = None

    if not api_key:
        raise ValueError(
            "Set GROQ_API_KEY in your environment, .env file, or "
            "Streamlit secrets."
        )

    return Groq(api_key=api_key)
