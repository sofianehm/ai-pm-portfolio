# ClaimTriage PRD

## Problem
Orvanne receives 25,000 home and motor claims a year by email or scanned letter. Handlers read and retype each one (15 min per email, 18 per letter): 6,550 hours, worth up to €275,000 a year at €42/h if no review were needed. Retyping also leaves errors in 4.5% of claims (27 of 600 audited).

Secondary: the 11-day wait for missing documents. Measured, not committed.

## Users
- **Primary: claims handler (Thomas).** Gets only the claims the system cannot open alone, with the flagged field, the reason and the source snippet; fixes them in seconds.
- **Secondary: claims director (Hélène).** Tracks the straight-through and error rates.
- **Secondary: fraud unit (Mireille).** Checks that handler alerts do not drop.
- **Affected, not a user: policyholder (Julien).** Never sees the tool; must never bear its errors.

## Current journey
Opening takes 25 min. Settlement takes 30 days, including 11 waiting for documents (46% of claims are incomplete at opening).

## What AI does
| Step | Today | V1 | Handler reviews when |
| --- | --- | --- | --- |
| Read and enter | 11 min | LLM extracts fields from the email or scanned letter; code creates the claim via API | Required field missing; two claims in one message; date in the future or after declaration; approximate amount; ambiguous type |
| Link | 3 min | Rule: contract number checked against the name, else a match score | Name mismatch; score below threshold; tie |
| Verify | 4 min | Rule: coverage, deductible, deadline | Any refusal |
| Route | 2 min | Rule: internal "simple claim" definition | Never at opening |
| Follow up | 5 min | LLM lists documents provided; rule compares them with those required | Automatic request for straight-through claims only; otherwise proposed to the handler |

A claim is straight-through when it is opened with no handler review. Settlement still needs a handler. Personal data stays in the EU.

## Out of scope
- Automatic settlement: the claims system requires a handler's approval (9 months to lift).
- Automatic refusal: internal rule under GDPR Article 22.
- Fraud detection: no labelled data; handlers still approve every payment.
- Web form and phone claims: already structured or typed.
- Bodily injury: health data.
- The 60% target: only 20% of claims are "simple".

## Acceptance criteria
Test set: 60 synthetic claims labelled with rules agreed with handlers, run on every change. A handler reviews a monthly production sample.

| Metric | Target | Human baseline |
| --- | --- | --- |
| Straight-through rate, emails and letters | ≥ 40% (provisional; confirmed after the first evaluation, step 4) | 0% |
| Straight-through claims with no field error | ≥ 96% | 95.5% |
| Type / amount / date accuracy | ≥ 98.0 / 98.7 / 98.8% | Same |
| Wrong contract, straight-through claims | 0 | 0.7% |

**Stop** if the straight-through rate stays below 33%: the gain (rate × €275,000 reading and entry only) would not repay the €180,000 budget within two years of use (assumption, to be confirmed with the sponsor).

60 cases cannot prove a one-point difference; step 5 sizes the pilot sample.

## Risks
| Risk | Who pays | Mitigation |
| --- | --- | --- |
| **Costliest: wrong contract linked** | Two policyholders (privacy breach); Orvanne (possible CNIL notification) | Name check, threshold, ties to a handler, zero-error target |
| Silent wrong field kills trust, as in 2023 | Orvanne: gain lost | Flagged field with snippet; monthly sample |
| Wrong type, wrong document request | Policyholder | Automatic requests for straight-through only |
| Fewer fraud catches at opening | Orvanne | Handlers approve every payment; alert volume tracked |
