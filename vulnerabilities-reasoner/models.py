from pydantic import BaseModel

from typing import Literal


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
