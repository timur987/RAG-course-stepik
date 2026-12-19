import asyncio

from rag_course_stepik.config import Config
from rag_course_stepik.llm import LLM
from rag_course_stepik.prompts import SYSTEM_PROMPT, USER_PROMPT
from rag_course_stepik.models.input_message import InputMessage
from rag_course_stepik.cli import parse_args
from rag_course_stepik.factory import build_knowledge_store, build_retriever
from rag_course_stepik.config import Config


async def run():
    args = parse_args()

    if not len(args.query):
        print("use --query with your question for a RAG")
        return

    config = Config()
    knowledge_store = build_knowledge_store(config)
    retriever = build_retriever(knowledge_store)
    config = Config()
    llm = LLM(
        base_url=config.llm_base_url,
        model=config.llm_model,
        api_key=config.llm_api_key,
        params={"temperature": 0},
    )

    # Retrieval external knowledge to be used
    external_knowledge = retriever.retrieve(args.query, top_k=args.top_k)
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
