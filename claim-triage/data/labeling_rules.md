# ClaimTriage labeling rules

*Version 1, 28 December 2026. All names, contracts and claims are fictional.*

## Principle
A label records what the message says. It does not say whether the message is true (fraud unit) or whether Orvanne pays (settlement). Nothing is guessed, and nothing comes from another system.

Two people applying these rules separately must write the same record.

## Fields
| Field | Format | When the message does not give it |
| --- | --- | --- |
| Contract number | As written | Empty |
| Policyholder name | As written | Empty |
| Claim type | One of: water damage, theft, fire, glass breakage, traffic accident, other | "other" if none applies |
| Date of loss | YYYY-MM-DD | Empty, plus "date to confirm" |
| Declaration date | Date the message was sent | Always known |
| Location | As written | Empty |
| Estimated amount | Euros, digits only | Empty, plus "amount to confirm" |
| Third party involved | Yes / no. A neighbour or another driver counts; an unknown thief does not | Empty |
| Documents provided | List of documents attached to the message. A document promised for later does not count | Empty list |

## Rules

**1. Attempted theft.** Classify as "theft" any claim describing a theft or an attempted theft, even if nothing was taken. Signs of an attempt: forced lock, item partly torn out, searched interior. A missing police report never changes the type.
- *Why:* the contract applies the same €350 deductible and police report requirement to both. The follow-up step requests the report, and settlement checks it before paying for a stolen item.
- *Theft:* car window broken, radio half torn out, nothing taken.
- *Glass breakage:* car window found broken, nothing touched inside.

**2. Relative date.** Convert it when the sending date leaves one possible answer. "Last Saturday" is the most recent Saturday before the sending date.
- *Example:* "last Saturday", sent on Wednesday 16 December 2026: 2026-12-12.

**3. Vague date.** Leave the date empty and add "date to confirm". Never write a default date.
- *Why:* the date decides the declaration deadline, the coverage and the duplicate check. A made-up date can turn a valid claim into a late one.
- *Example:* "early December": empty, "date to confirm".

**4. Approximate or missing amount.** Write the amount given and add "amount to confirm". For a range, write the midpoint. With no amount, leave the field empty and add the same flag.
- *Why:* a flagged amount decides nothing before settlement (see PRD, gate 0 result).
- *Examples:* "about 800 euros": 800, flagged. "Between 800 and 1,000 euros": 900, flagged.

**5. Missing contract number.** Leave it empty, even if the sender's email could identify the contract.
- *Why:* finding the contract is the job of the linking step. A number absent from the message would reward a model that invents one.

**6. Misspelled name.** Write the name as the policyholder wrote it.
- *Why:* the linking step compares this name with the contract. Correcting it here would hide the mismatch it looks for.
- *Example:* signed "Julien Faur", sent from julien.faure@example.com: "Julien Faur".

**7. Two claims in one message.** Write one record per claim, each with its own type and date.
- *Example:* "My car was scratched on Saturday, and on Monday my cellar flooded": one "other" (no collision described) and one "water damage".

**8. Amount in words.** Convert it to digits, with no flag if it is exact.
- *Example:* "eight hundred and fifty euros": 850.

**9. Scanning noise.** Correct a character only when one reading is possible. Otherwise leave the field empty.
- *Examples:* "8OO €": 800. "Contract 4?71": empty.

**10. Smoke without flames.** Classify damage caused by smoke or soot as "fire", even when the message says there were no flames.
- *Example:* "the oven filled the kitchen with black smoke, no flames, the walls are covered in soot": "fire".

**11. One event, one record.** Damage caused by the same event goes in one record. If only glass is damaged, the type is "glass breakage". If the damage goes further, the type follows the cause, and a storm is "other".
- *Why:* splitting one event could charge the policyholder two deductibles and lose the total amount.
- *Example:* hail breaks a skylight and soaks the attic insulation: one record, "other".
