from pydantic import BaseModel

class Question(BaseModel):
    question: str
    marks: int