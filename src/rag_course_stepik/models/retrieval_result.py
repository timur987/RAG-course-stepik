from dataclasses import dataclass

@dataclass
class RetrievalResult:
    doc_id: int
    score: int
    text: str

    def __repr__(self):
        return f"doc_id: {self.doc_id}, score: {self.score}\n{self.text}"

    def __str__(self):
            return self.__repr__()
