from dotenv import load_dotenv
import os
from pathlib import Path

class Config:
    def __init__(self):
        load_dotenv()
        self._llm_base_url = os.getenv("LLM_BASE_URL", None)
        self._llm_model = os.getenv("LLM_MODEL", None)
        self._llm_api_key = os.getenv("LLM_API_KEY", None)
        self._datasets_path = Path(__file__).resolve().parent.parent.parent / "datasets/qi_lir_news"

    @property
    def llm_base_url(self):
        return self._llm_base_url

    @property
    def llm_model(self):
        return self._llm_model

    @property
    def llm_api_key(self):
        return self._llm_api_key

    @property
    def get_ru_dataset_path(self):
        return self._datasets_path / "ru.txt"
    
    @property
    def get_evals_dataset_path(self):
        return self._datasets_path / "evaluation.csv"
