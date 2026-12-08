from pydantic_ai import UsageLimits
from pathlib import Path
import asyncio

from excel_report import save_budget

BASE_DIR = Path(__file__).resolve().parent


async def main():
    from agent import agent

    source = (BASE_DIR / "budget_plan.txt").read_text(encoding="utf-8")
    if not source.strip():
        raise ValueError("Заполните budget_plan.txt описанием бюджета.")
    result = await agent.run(
        source, usage_limits=UsageLimits(request_limit=3)
    )
    output = save_budget(result.output, BASE_DIR / "budget.xlsx")
    print(f"Отчёт сохранён: {output}")


if __name__ == "__main__":
    asyncio.run(main())
