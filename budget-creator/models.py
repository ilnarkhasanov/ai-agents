from typing import Literal

from decimal import Decimal

from pydantic import BaseModel, Field


class BudgetItem(BaseModel):
    category: str = Field(min_length=1, max_length=100)
    name: str = Field(min_length=1, max_length=200)
    amount: Decimal | None = Field(default=None, ge=0, le=10**12, decimal_places=2)
    note: str = Field(default="", max_length=500)


class BudgetReport(BaseModel):
    period: str = Field(min_length=1, max_length=100)
    items: list[BudgetItem] = Field(min_length=1, max_length=200)


class Finding(BaseModel):
    id: str
    package: str
    installed_version: str
    severity: Literal["LOW", "MEDIUM", "HIGH", "CRITICAL"]
    description: str
    fixed_version: str | None = None


class ScanReport(BaseModel):
    image: str
    findings: list[Finding]


class FindingReview(BaseModel):
    finding_id: str
    explanation: str
    recommended_action: str
    missing_information: list[str]


class AnalysisReport(BaseModel):
    summary: str
    findings: list[FindingReview]
