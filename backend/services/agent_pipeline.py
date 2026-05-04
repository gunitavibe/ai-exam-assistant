from backend.agents.classifier import classify
from backend.agents.planner import create_plan
from backend.agents.generator import generate_answer
from backend.agents.evaluator import evaluate
from backend.utils.cache import cache

def run_pipeline(question, marks):

    key = f"{question}_{marks}"

    if key in cache:
        return cache[key]

    subject = classify(question)
    plan = create_plan(marks, subject)

    answer = generate_answer(question, plan, marks, subject)
    final_answer = evaluate(answer, marks)

    cache[key] = final_answer

    return final_answer