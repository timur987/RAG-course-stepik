from pathlib import Path

from rag_course_stepik.word_storage import WordKnowledgeStorage
from rag_course_stepik.word_retriever import WordRetriever

def build_knowledge_store() -> WordKnowledgeStorage:
    data_path = Path(__file__).resolve().parent.parent.parent / "datasets/qi_lir_news/ru.txt"
    return WordKnowledgeStorage().load_documents_from_file(data_path)


def build_retriever(storage: WordKnowledgeStorage) -> WordRetriever:
    return WordRetriever(storage=storage)
