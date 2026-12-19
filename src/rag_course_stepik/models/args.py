from dataclasses import dataclass

@dataclass(frozen=True)
class Args:
    top_k: int
    query: str


