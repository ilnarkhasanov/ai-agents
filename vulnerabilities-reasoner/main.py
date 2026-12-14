import asyncio

from agent import agent
from pydantic_ai import UsageLimits
from models import ScanReport

from pathlib import Path

source = ScanReport.model_validate_json(Path("test_data.json").read_text(encoding="utf-8"))
destination = Path("result.json")


async def main() -> None:
    async with asyncio.timeout(200):
        result = await agent.run(source.model_dump_json(), usage_limits=UsageLimits(request_limit=3))
    destination.write_text(result.output.model_dump_json())


if __name__ == "__main__":
    asyncio.run(main())

