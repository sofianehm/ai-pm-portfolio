# ClaimTriage PRD

*v4, 28 December 2026: gate 0 result and decision. v3, 20 December 2026: steering committee amendments (CTO, risk officer, sponsor).*

## Problem
Orvanne receives 25,000 home and motor claims a year by email (19,000) or scanned letter (6,000). Handlers read and retype each one (15 min per email, 18 per letter), then link, verify, route and request documents: 25 min per claim on average. Retyping leaves errors in 4.5% of claims (27 of 600 audited).

**Value.** Reading and entry use 6,550 hours a year (€275,000 at €42/h). This is capacity freed, not savings: no position will be cut. Showable savings are €60,000 a year of temp staff and overtime during peaks, and a €70,000 hire planned for 2027, postponed to September 2027 pending the pilot.

**Customer.** The document request goes out about 4 days after the declaration on average (3 days before opening, 1 to open); Julien waited 12. Time to document request is the indicator reported to the executive committee, not a stop criterion.

## Users
- **Claims handler (Thomas):** gets only the claims the system cannot open alone, with the flagged field, the reason and the source snippet.
- **Claims director (Hélène, sponsor):** tracks straight-through rate, errors and time to document request.
- **Fraud unit (Mireille):** compares fraud alerts per 1,000 claims, straight-through vs holdout.
- **Policyholder (Julien), affected, not a user:** never sees the tool; must never bear its errors.

## What AI does
| Step | Today | V1 | Handler reviews when |
| --- | --- | --- | --- |
| Sort | Part of reading | Rule: replies and emails with a claim reference go to the current queue. The extraction call also flags new claims (31,000 emails a year for 19,000 claims) | Not clearly a new claim: current queue, as today |
| Read and enter | 15 min (email), 18 (letter) | LLM extracts the fields. An approximate or missing amount is flagged "amount to confirm" | Required field missing (name, type, date of loss or location); two claims in one message; date in the future or after declaration; ambiguous type |
| Link | 3 min | Rule: contract number checked against the name, else a match score; sender's email checked against the contract's | Name or email mismatch; score below threshold; tie |
| Create | – | Code checks for a duplicate (same contract, date of loss, type), then creates the claim via API | Probable duplicate; never archived automatically |
| Verify | 4 min | Rule: coverage, deductible, deadline. With a flagged amount, the deductible check waits for the quote or invoice | Any refusal |
| Route | 2 min | Rule: internal "simple claim" definition. A claim with a flagged amount is never "simple" | Never at opening |
| Follow up | 5 min | LLM lists documents provided; rule compares them with those required | Automatic request for straight-through claims only, as a reply to the sender, with no contract data; otherwise proposed to the handler |

A claim is straight-through when it is opened with no handler review; settlement still needs a handler, who confirms any flagged amount. Scanned letters join V1 only if a test on 50 real letters, handwritten included, meets the email targets without delaying the 6-month milestone; otherwise V1.1. Personal data stays in the EU.

## Out of scope
- Automatic settlement and the 60% target: settlement needs a handler's approval (9 months to lift) and only 20% of claims are "simple". See Roadmap.
- Automatic refusal: internal rule under GDPR Article 22.
- Fraud detection: no labelled data; handlers still approve every payment.
- Web form and phone claims: already structured or typed.
- Bodily injury: health data.

## Acceptance criteria
Test set: 60 synthetic claims labelled with rules agreed with handlers, including non-claim emails and duplicates, run on every change. A handler reviews a monthly production sample. Quality metrics apply to straight-through claims and are reported by channel; claims reviewed by a handler are reported separately.

| Metric | Target | Human baseline |
| --- | --- | --- |
| Straight-through rate | 45.5% of email claims, i.e. 85% of eligible claims (working assumption); stop below 40.9% | 0% |
| Claims with no field error | ≥ handlers on the same claims | Audit re-cut to claims with no review trigger, then claim by claim in shadow mode |
| Type / amount / date accuracy | ≥ handlers on the same claims | Same |
| Wrong contract | Below handlers on the same claims, with a bound proven on a sample sized before the shadow pilot | Same (0.7% on all claims) |
| Claims created in error (non-claim, duplicate) | Maximum rate set before the shadow pilot | – |
| Fraud alerts per 1,000 claims | No drop beyond chance vs a random share of straight-through-eligible claims still opened by handlers (working assumption: 10%; size and alert level set before the shadow pilot), same period | Holdout |

## Go/no-go gates
**Value assumptions, to confirm with the sponsor.** Payback within 2 years of launch, i.e. 1.5 years of use: €120,000 a year. Temp staff alone (€60,000) is not enough, so the hire must be avoided (€70,000, 1,667 h), plus €50,000 of temp staff and overtime (794 h at an assumed €63/h): 2,461 hours. Gate 0 measured 19 min saved per straight-through email (whole opening, on claims with no trigger), so the stop threshold is 7,772 emails a year, 40.9% of email claims. Letters are not measured yet. Not yet counted: year-2 running cost (API, maintenance, holdout ≈ €10,000) and peaks, where water damage passes straight-through less often.

| Gate | When | Stop if |
| --- | --- | --- |
| 0 | Before any build: handlers tag 200 recent claims against the review triggers and time each step | Ceiling (share with no trigger) below the threshold |
| 1 | Offline evaluation: synthetic results weighted by the real difficulty mix | Estimated rate below the threshold |
| 2 | Shadow-mode pilot on real claims | Rate below the threshold, or more errors than handlers on the same claims |
| 3 | Production | Fraud alerts per 1,000 claims drop beyond chance vs the holdout |

**Gate 0 result (200 random email claims): continue, with conditions.** 92 claims had no trigger (46%, or 41.4% after the 10% holdout: too close to the 40.9% threshold). 27 more had an approximate amount as their only trigger. It is now a flag, because a handler confirms the amount at settlement. The ceiling becomes 59.5% (95% interval: 53% to 66%), or 53.5% after the holdout.

1. A flagged amount decides nothing before settlement.
2. The flag adds at most 8 min at settlement, timed before the shadow-mode pilot on about 30 real claims with the flag and 30 comparable ones without. Otherwise it becomes a review trigger again.
3. The system opens at least 85% of eligible claims with no handler review. Below 76%, the project stops.

A wrong contract in production triggers the kill switch: straight-through pauses, all claims go back to handlers, the DPO assesses notification, and the case joins the test set before restart. 60 cases cannot prove a one-point difference; the sample is sized before the shadow pilot.

## Risks
| Risk | Who pays | Mitigation |
| --- | --- | --- |
| **Costliest: wrong contract linked** | Declarant (wrong coverage check); another policyholder (data mixed with a stranger's claim); Orvanne (possible CNIL notification) | Name and email checks; ties to a handler; requests to the sender only, with no contract data; kill switch |
| Silent wrong field kills trust, as in 2023 | Orvanne: gain lost | Flagged field with snippet; comparison with handlers on the same claims; monthly sample |
| Wrong type, wrong document request | Policyholder | Automatic requests for straight-through claims only |
| Fewer fraud catches at opening | Orvanne | Holdout group; original message shown at payment approval |

## Roadmap
- **6 months:** first email claims opened straight-through if gates 0 to 2 pass; time to document request reported to the executive committee.
- **End of 2027:** automatic settlement of simple glass-breakage claims (about 6,800 a year, 14% of claims), if the lock works start in January (CTO costing requested) and V1 quality holds.
- **Then:** extension segment by segment, each measured before it opens.
