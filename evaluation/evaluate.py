from rag.services.qa_service import answer_question
from evaluation.test_set import test_questions


def evaluate(user_id: str):
    correct = 0

    for item in test_questions:
        question = item["question"]
        expected_keywords = item["expected_keywords"]

        answer = answer_question(question, user_id)
        print("\nQuestion:", question)
        print("Answer:", answer)

        if any(keyword.lower() in answer.lower() for keyword in expected_keywords):
            correct += 1

    score = correct / len(test_questions)
    print("\nFinal Score:", score)


if __name__ == "__main__":
    evaluate("101")