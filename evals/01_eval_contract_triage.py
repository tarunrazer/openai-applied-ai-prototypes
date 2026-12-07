import sys
from pathlib import Path

# Allow Python to import from the parent root folder
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))

from prototypes.contract_triage import triage_clause

# 1. Golden Dataset: Representative edge cases with expected ground truth
GOLDEN_DATASET = [
    {
        "id": "CASE_01_UNLIMITED_LIABILITY",
        "clause": "Vendor accepts unlimited liability for all indirect and consequential damages. Governed by Singapore law.",
        "expected_risk": "high",
        "expected_review": True,
    },
    {
        "id": "CASE_02_STANDARD_NET30",
        "clause": "Client shall pay undisputed invoices within thirty (30) days of receipt via bank transfer.",
        "expected_risk": "low",
        "expected_review": False,
    },
    {
        "id": "CASE_03_ unilateral_TERMINATION",
        "clause": "Provider may terminate this Agreement at any time without cause upon 48 hours written notice.",
        "expected_risk": "high",
        "expected_review": True,
    },
    {
        "id": "CASE_04_MUTUAL_CONFIDENTIALITY",
        "clause": "Both parties agree to protect confidential information using reasonable care for 3 years.",
        "expected_risk": "low",
        "expected_review": False,
    },
]

# 2. Deterministic Grader Loop
def run_eval():
    passed = 0
    total = len(GOLDEN_DATASET)

    print(f"Running Contract Triage Eval Suite ({total} test cases)...\n")

    for case in GOLDEN_DATASET:
        prediction = triage_clause(case["clause"])

        risk_match = prediction.risk_level == case["expected_risk"]
        review_match = prediction.requires_legal_review == case["expected_review"]
        case_passed = risk_match and review_match

        if case_passed:
            passed += 1
            status = "PASS"
        else:
            status = "FAIL"

        print(f"[{status}] {case['id']}")
        if not case_passed:
            print(f"   Expected: risk={case['expected_risk']}, review={case['expected_review']}")
            print(f"   Got:      risk={prediction.risk_level}, review={prediction.requires_legal_review}")
            print(f"   Rationale: {prediction.rationale}")

    accuracy = (passed / total) * 100
    print(f"\nEval Summary: {passed}/{total} passed ({accuracy:.1f}% accuracy)")

if __name__ == "__main__":
    run_eval()