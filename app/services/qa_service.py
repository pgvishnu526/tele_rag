from rag.pipeline import ask_question


def answer_question(question: str, user_id: str) -> str:
    return ask_question(question, user_id)
