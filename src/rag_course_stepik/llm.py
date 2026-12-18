from typing import Any
from openai import AsyncOpenAI

from rag_course_stepik.models.input_message import InputMessage
from rag_course_stepik.models.ai_answer import AIAnswer
from rag_course_stepik.llm_call_error import LLMCallError

class LLM:
    def __init__(self, *, base_url: str, model: str, api_key: str, params: dict[str, Any]) ->  None:
        self._client = AsyncOpenAI(base_url=base_url, api_key=api_key)
        self._model = model
        self._params = params

    async def call(self, messages: list[InputMessage], **kwargs: Any) -> AIAnswer:
        response = await self._client.chat.completions.create(
            model=self._model,
            messages=[msg.model_dump() for msg in messages],
            **self._params,
            **kwargs,
        )
        if response.choices[0].message.content is None:
            raise LLMCallError(message="Provided did not respond")
        return AIAnswer(
            content=response.choices[0].message.content,
            input_tokens=response.usage.prompt_tokens,
            output_tokens=response.usage.completion_tokens,
        )
