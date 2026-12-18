from collections import defaultdict
from pathlib import Path
from typing import Self

from rag_course_stepik.word_normalizer import extract_words


class WordKnowledgeStorage:
    def __init__(self) -> None:
        self.documents: dict[int, str] = {} # doc_id => text
        self.inverted_index = defaultdict(set)

    def load_documents_from_file(self, path: Path) -> Self:
        with open(path, encoding="utf-8") as f:
            documents = f.read().split("\n\n")

        for index, text in enumerate(documents):
            doc_id = index + 1
            self.documents[doc_id] = text
            words = extract_words(text)
            for word in words:
                self.inverted_index[word].add(doc_id)

        return self

    def get_document_text(self, doc_id: int) -> str | None:
        return self.documents.get(doc_id)

    def __contains__(self, word: str) -> bool:
        return word in self.inverted_index

    def __getitem__(self, word: str) -> set[int] | None:
        return self.inverted_index.get(word)
