import argparse
import asyncio
from pathlib import Path

from rag_course_stepik.config import Config
from rag_course_stepik.llm import LLM
from rag_course_stepik.word_storage import WordKnowledgeStorage
from rag_course_stepik.word_retriever import WordRetriever
from rag_course_stepik.prompts import SYSTEM_PROMPT, USER_PROMPT
from rag_course_stepik.models.input_message import InputMessage

data_path = Path(__file__).resolve().parent.parent.parent / "datasets/qi_lir_news/ru.txt"


async def run():
    parser = argparse.ArgumentParser()
    parser.add_argument("-k", default=3, type=int, help="Number of articles to retrieve")
    parser.add_argument("--query", default="", type=str, help="Question for RAG system")
    args = parser.parse_args()

    if not len(args.query):
        print("use --query with your question for a RAG")
        return

    knowledge_store = WordKnowledgeStorage().load_documents_from_file(data_path)
    retriever = WordRetriever(storage=knowledge_store)
    config = Config()
    llm = LLM(
        base_url=config.llm_base_url,
        model=config.llm_model,
        api_key=config.llm_api_key,
        params={"temperature": 0},
    )

    # Retrieval external knowledge to be used
    external_knowledge = retriever.retrieve(args.query, top_k=args.k)
    print("==== EXTERNAL KNOWLEDGE ====")
    for knowledge in external_knowledge:
        print(knowledge, end="\n")

    # Build prompt
    system_prompt = SYSTEM_PROMPT.substitute({"lang": "russian"})
    user_prompt = USER_PROMPT.substitute({
        "query": args.query,
        "context": "\n\n".join([ek.text for ek in external_knowledge]),
    })
    print(f"==== SYSTEM PROMPT ====\n{system_prompt}\n===== USER PROMPT =====\n{user_prompt}\n")

    messages = [
        InputMessage(role="system", content=system_prompt),
        InputMessage(role="user", content=user_prompt),
    ]

    # Calling an LLM
    answer = await llm.call(messages)
    print(answer)


def main():
    asyncio.run(run())
