from pathlib import Path
import pymorphy3
import re


stop_words_path = Path(__file__).resolve().parent.parent.parent / "datasets/stop_words_ru.txt"
morph = pymorphy3.MorphAnalyzer()


def lemmatize_word(word: str) -> str:
    return morph.parse(word)[0].normal_form


def load_stop_words(path: Path) -> set[str]:
    if not path.exists():
        return set()
    
    return {
        lemmatize_word(line.strip().lower())
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    }


stop_words: set[str] = load_stop_words(stop_words_path)


def extract_words(text: str) -> set[str]:
    tokens = re.findall(r"\b[а-яa-z0-9]+(?:-[а-яa-z0-9]+)*\b", text.lower().replace("ё", "е"))
    lemmas = []
    for token in tokens:
        if token in stop_words:
            continue

        lemma = lemmatize_word(token)
        if lemma not in stop_words:
            lemmas.append(lemma)
    
    return set(lemmas)
