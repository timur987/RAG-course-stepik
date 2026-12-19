from rag_course_stepik.config import Config
from rag_course_stepik.word_storage import WordKnowledgeStorage
from rag_course_stepik.word_retriever import WordRetriever

def build_knowledge_store(config: Config) -> WordKnowledgeStorage:
    return WordKnowledgeStorage().load_documents_from_file(config.get_ru_dataset_path)


def build_retriever(storage: WordKnowledgeStorage) -> WordRetriever:
    return WordRetriever(storage=storage)
