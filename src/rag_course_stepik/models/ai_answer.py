from pydantic import BaseModel, Field

class AIAnswer(BaseModel):
    content: str = Field(description="Текст ответа")
    input_tokens: int = Field(description="Количество входных токенов")
    output_tokens: int = Field(description="Количество выходных токенов")

    def __repr__(self):
        return f"==== ANSWER ====\n{self.content}\nInput tokens: {self.input_tokens}\nOutput tokens: {self.output_tokens}"

    def __str__(self):
        return self.__repr__()
