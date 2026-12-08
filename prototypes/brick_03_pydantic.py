from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class ClauseReview(BaseModel):
    risk_level: Literal["low", "medium", "high"]
    requires_review: bool = Field(default=False)
    confidence_score: float = Field(ge=0.0, le=1.0)
    summary: str = Field(max_length=200)


valid_data = {
    "risk_level": "low",
    "requires_review": False,
    "confidence_score": 0.95,
    "summary": "This clause is low risk and does not require review."
}

review = ClauseReview(**valid_data)
print("Review: ", review)
print("Review type: ", type(review))
print("Risk level: ", review.risk_level)
print("Requires review: ", review.requires_review)
print("Confidence score: ", review.confidence_score)
print("Summary: ", review.summary)

invalid_data = {
    "risk_level": "low",
    "requires_review": False,
    "confidence_score": 1.95,
    "summary": "This clause is low risk and does not require review."
}

try:
    review = ClauseReview(**invalid_data)
    print("Review: ", review)
except ValidationError as e:
    print("Validation error: ", e)


