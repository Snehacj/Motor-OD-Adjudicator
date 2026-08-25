import json

from groq import Groq

from app.config import settings
from app.agents.prompts import (
    SYSTEM_PROMPT,
    USER_PROMPT_TEMPLATE,
)


class AdjudicatorAgent:

    def __init__(self):

        if not settings.groq_api_key:
            raise ValueError(
                "GROQ_API_KEY is not configured."
            )

        self.client = Groq(
            api_key=settings.groq_api_key
        )

        self.model = "openai/gpt-oss-120b"

    def assess(
        self,
        claim_id: str,
        vehicle_age_years: float,
        engine_cc: int,
        vehicle_type: str,
        policy_type: str,
        ncb_percentage: int,
        zero_depreciation_active: bool,
        claim_line_items: list[dict],
        claim_memory: list[dict],
        calculation_result: dict,
    ) -> str:

        user_prompt = USER_PROMPT_TEMPLATE.format(
            claim_id=claim_id,
            vehicle_age_years=vehicle_age_years,
            engine_cc=engine_cc,
            vehicle_type=vehicle_type,
            policy_type=policy_type,
            ncb_percentage=ncb_percentage,
            zero_depreciation_active=(
                zero_depreciation_active
            ),
            claim_line_items=json.dumps(
                claim_line_items,
                indent=2,
                default=str,
            ),
            claim_memory=json.dumps(
                claim_memory,
                indent=2,
                default=str,
            ),
            calculation_result=json.dumps(
                calculation_result,
                indent=2,
                default=str,
            ),
        )

        response = self.client.chat.completions.create(
            model=self.model,
            temperature=0,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
        )

        return response.choices[0].message.content