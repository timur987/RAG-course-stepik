import argparse

from rag_course_stepik.models.args import Args


def parse_args() -> Args:
    parser = argparse.ArgumentParser()
    parser.add_argument("-k", default=3, type=int, help="Number of articles to retrieve")
    parser.add_argument("--query", default="", type=str, help="Question for RAG system")
    args = parser.parse_args()

    return Args(top_k=args.k, query=args.query)
