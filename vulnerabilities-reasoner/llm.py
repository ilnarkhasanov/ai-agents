from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider

from config import MODEL_NAME, LLM_PROVIDER_URL

model = OpenAIChatModel(
    model_name=MODEL_NAME, provider=OpenAIProvider(base_url=LLM_PROVIDER_URL)
)

