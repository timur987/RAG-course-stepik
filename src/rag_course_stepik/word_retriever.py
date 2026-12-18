from collections import defaultdict

from rag_course_stepik.word_storage import WordKnowledgeStorage
from rag_course_stepik.models.retrieval_result import RetrievalResult
from rag_course_stepik.word_normalizer import extract_words

class WordRetriever:
    def __init__(self, storage: WordKnowledgeStorage) -> None:
        self.storage = storage

    def retrieve(self, query: str, top_k: int) -> list[RetrievalResult]:
        query_words = extract_words(query)

        candidate_docs = defaultdict(int)
        for word in query_words:
            if word in self.storage:
                for doc_id in self.storage[word]:
                    candidate_docs[doc_id] += 1

        sorted_docs = sorted(
            candidate_docs.items(),
            key=lambda x: x[1],
            reverse=True,
        )
        top_docs = sorted_docs[:top_k]
        return [
            RetrievalResult(doc_id, count, self.storage.get_document_text(doc_id))
            for doc_id, count in top_docs
        ]
