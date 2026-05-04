def classify(question: str):
    q = question.lower()

    if any(word in q for word in ["sql", "dbms", "database"]):
        return "DBMS"
    elif any(word in q for word in ["c program", "code", "function"]):
        return "PROGRAMMING"
    elif any(word in q for word in ["law", "force", "energy"]):
        return "PHYSICS"
    else:
        return "GENERAL"