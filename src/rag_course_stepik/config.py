from dotenv import load_dotenv
import os

class Config:
    def __init__(self):
        load_dotenv()
        self._llm_base_url = os.getenv("LLM_BASE_URL", None)
        self._llm_model = os.getenv("LLM_MODEL", None)
        self._llm_api_key = os.getenv("LLM_API_KEY", None)

    @property
    def llm_base_url(self):
        return self._llm_base_url

    @property
    def llm_model(self):
        return self._llm_model

    @property
    def llm_api_key(self):
        return self._llm_api_key
