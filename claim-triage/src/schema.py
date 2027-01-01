"""python claim-triage/src/schema.py - What the LLM must extract from one message."""

from datetime import date
from typing import Literal

from pydantic import BaseModel


# "X | None" without a default value: the field can be None, but it cannot be omitted.
class Claim(BaseModel):
    contract_number: str | None
    policyholder_name: str | None
    claim_type: Literal["water damage", "theft", "fire", "glass breakage", "traffic accident", "other"]
    date_of_loss: date | None
    location: str | None
    estimated_amount: float | None
    amount_to_confirm: bool
    third_party_involved: Literal["yes", "no"] | None
    documents_provided: list[
        Literal["photos", "quote", "invoice", "accident report", "police report", "water damage report", "other"]
    ]


class Extraction(BaseModel):
    claims: list[Claim]  # empty if the message is not a claim


if __name__ == "__main__":
    import json
    from pathlib import Path

    from pydantic import ValidationError

    def check_refused(claim, field, error_type):
        """Check that the claim is refused, because of this field only."""
        try:
            Claim.model_validate(claim)
        except ValidationError as e:
            errors = [(error["loc"][0], error["type"]) for error in e.errors()]
            assert errors == [(field, error_type)], errors
        else:
            raise AssertionError(f"claim accepted, but {field} should be refused")

    # The ground truth passes (date_to_confirm is ignored: the code will compute it)
    path = Path(__file__).parent.parent / "data" / "ground_truth.jsonl"
    with open(path, encoding="utf-8") as f:
        messages = [json.loads(line) for line in f if line.strip()]
    extractions = [Extraction.model_validate({"claims": message["claims"]}) for message in messages]
    nb_claims = sum(len(extraction.claims) for extraction in extractions)
    assert nb_claims == 59, nb_claims
    print(f"OK: {nb_claims} ground truth claims accepted")

    valid_claim = {
        "contract_number": "HAB-204817",
        "policyholder_name": "Sophie Marchand",
        "claim_type": "water damage",
        "date_of_loss": "2026-11-02",
        "location": "Nantes",
        "estimated_amount": 1340,
        "amount_to_confirm": False,
        "third_party_involved": None,
        "documents_provided": ["photos", "quote"],
    }

    Claim.model_validate({**valid_claim, "estimated_amount": None})
    print("OK: estimated_amount = None accepted")

    check_refused({**valid_claim, "claim_type": "flood"}, "claim_type", "literal_error")
    print("OK: claim_type = 'flood' refused")

    check_refused({**valid_claim, "documents_provided": ["selfie"]}, "documents_provided", "literal_error")
    print("OK: documents_provided = ['selfie'] refused")

    assert len(valid_claim) == 9
    for field in valid_claim:
        check_refused({k: v for k, v in valid_claim.items() if k != field}, field, "missing")
    print("OK: a claim without any one of the 9 fields is refused")
