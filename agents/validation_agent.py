
from pydantic import BaseModel, Field, ValidationError
from typing import Optional


class ScenarioInput(BaseModel):
    scenario_id: str = Field(min_length=1)
    message: str = Field(min_length=1)
    source: Optional[str] = "demo"


def validate_scenario(data: dict):
    try:
        scenario = ScenarioInput(**data)

        return {
            "valid": True,
            "scenario": scenario.model_dump(),
            "error": None
        }

    except ValidationError as error:
        return {
            "valid": False,
            "scenario": None,
            "error": error.errors()
        }
