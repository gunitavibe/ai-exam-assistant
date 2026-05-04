from backend.services.llm_service import call_llm

def generate_answer(question, plan, marks, subject):
    system_prompt = f"""
You are a university exam answer generator.

Subject: {subject}

Rules:
- Follow marks strictly
- Keep language simple

Plan: {plan}

Format:
1. Definition
2. Explanation
3. Key Points (if marks >=5)
"""

    user_prompt = f"{question} (Answer for {marks} marks)"

    return call_llm(system_prompt, user_prompt)