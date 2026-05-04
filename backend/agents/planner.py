def create_plan(marks: int, subject: str):
    if marks == 2:
        return "definition_only"
    elif marks == 5:
        return "short_explanation_with_points"
    else:
        return f"detailed_answer_with_examples_for_{subject}"