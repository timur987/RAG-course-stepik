import asyncio
import csv
import sys

from rag_course_stepik.cli import parse_args
from rag_course_stepik.config import Config
from rag_course_stepik.factory import build_knowledge_store, build_retriever


async def run():
    config = Config()
    knowledge_storage = build_knowledge_store(config)
    retriever = build_retriever(knowledge_storage)
    args = parse_args()

    questions = []
    csv_path = config.get_evals_dataset_path
    with open(csv_path, encoding="utf-8") as file:
        reader = csv.DictReader(f=file)
        if set(reader.fieldnames) != {"question", "answer", "doc_ids"}:
            print("CSV должен содержать колонки: question, answer, docs_ids", file=sys.stderr)
            sys.exit(1)

        for row in reader:
            expected_ids = {
                int(x.strip())
                for x in row["doc_ids"].split(",")
                if x.strip()
            }
            questions.append(
                {
                    "question": row["question"],
                    "expected_ids": expected_ids,
                    "answer": row.get("answer", ""),
                }
            )
    total_hit = 0.0
    for idx, q in enumerate(questions, 1):
        query = q["question"]
        expected_ids = q["expected_ids"]
        retrieved_ids = [
            knowledge.doc_id
            for knowledge in retriever.retrieve(query, top_k=args.top_k)
        ]
        hit_rate = bool(set(retrieved_ids) & set(expected_ids))
        total_hit += int(hit_rate)
        print(f"{idx}. {'✓' if hit_rate else '✗'} | expected={expected_ids} got={retrieved_ids}")

    qty = len(questions)
    hit_rate_total = total_hit / qty if qty else 0

    print("\n===== FINAL RESULTS =====")
    print(f"N queries: {qty}")
    print(f"Hit Rate@{args.top_k}: {hit_rate_total:.2f}")

def main():
    asyncio.run(run())
