from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider
from config import LLM_PROVIDER_URL, MODEL_NAME
from models import BudgetReport

model = OpenAIChatModel(
    model_name=MODEL_NAME, provider=OpenAIProvider(base_url=LLM_PROVIDER_URL)
)

agent = Agent(
    model=model,
    output_type=BudgetReport,
    instructions=(
        "Я тебе передаю описание пожеланий по моему месячному бюджету. "
        "Подготовь структурированные данные бюджета на русском языке, суммы в рублях. "
        "Укажи период и раздели траты по категориям и статьям без двойного учёта. "
        "Сохраняй суммы из исходного описания. Если сумма не указана, напиши примерные цены. "
        "Не возвращай строки итогов: их рассчитает Excel. "
        "Файл создаст программа из твоих данных."
    ),
)
