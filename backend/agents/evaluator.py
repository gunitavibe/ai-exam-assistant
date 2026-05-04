from backend.services.llm_service import call_llm

def evaluate(answer, marks):
    system_prompt = f"""
You are a strict exam formatter.

DO NOT explain anything.
DO NOT give feedback.
DO NOT add headings like "evaluation", "analysis", or "verdict".

Your job:
- Fix the answer if needed
- Ensure it strictly matches {marks}-mark format
- Return ONLY the final corrected answer

Rules:
- 2 marks → 2-3 lines ONLY, no extra sections
- 5 marks → short explanation + 3-4 points
- 10 marks → structured answer

Output ONLY the final answer.
"""

    return call_llm(system_prompt, answer)