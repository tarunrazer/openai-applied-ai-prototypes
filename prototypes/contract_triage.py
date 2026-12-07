import os
from pathlib import Path
from typing import Literal
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field

# Load API key from root .env
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=ENV_PATH)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 1. Define the strict output schema using Pydantic
class ContractTriageResult(BaseModel):
    clause_type: Literal["liability", "termination", "data_privacy", "payment", "other"]
    risk_level: Literal["low", "medium", "high"]
    governing_law: str = Field(description="Jurisdiction mentioned, or 'Not specified'")
    requires_legal_review: bool
    rationale: str = Field(description="One crisp sentence explaining the risk rating")

# 2. Function to analyze a raw contract clause
def triage_clause(clause_text: str) -> ContractTriageResult:
    response = client.responses.parse(
        model="gpt-4o-mini",
        input=[
            {
                "role": "system",
                "content": (
                    "You are an enterprise legal-ops triage assistant. Classify contract clauses using these strict rules:\n"
                    "- HIGH risk (requires_legal_review=True): Unlimited liability, unilateral termination without cause under 30 days, or uncapped indemnities.\n"
                    "- MEDIUM risk (requires_legal_review=True): Non-standard payment terms (>60 days), ambiguous IP ownership, or non-local governing law.\n"
                    "- LOW risk (requires_legal_review=False): Standard mutual confidentiality (2-5 years), standard Net-30 payment terms, or mutual termination with >=30 days notice."
                ),
            },
            {"role": "user", "content": clause_text},
        ],
        text_format=ContractTriageResult,
    )
    return response.output_parsed

# 3. Test with a realistic enterprise clause
if __name__ == "__main__":
    sample_clause = (
        "Vendor shall have unlimited liability for all indirect, consequential, "
        "or punitive damages arising from data breaches. Governed by the laws of Singapore."
    )

    result = triage_clause(sample_clause)
    print("Clause Type:   ", result.clause_type)
    print("Risk Level:    ", result.risk_level)
    print("Governing Law: ", result.governing_law)
    print("Legal Review?: ", result.requires_legal_review)
    print("Rationale:     ", result.rationale)