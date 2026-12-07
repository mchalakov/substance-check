# Review examples

These are manual evaluation scenarios, not executed automated tests.

| Input | Evidence-quality criterion |
|---|---|
| Ibuprofen | Both PHARM possible THC interference and FRAMAR conditional non-detection remain visible. |
| Tramadol | Conflicting PHARM and FRAMAR observations retain their source scope. |
| Phenobarbital | Conditional non-detection and possible BZO signal are not merged. |
| Ephedrine | PHARM AMP and FRAMAR MET are distinct claims. |
| Poppy seeds | Actual analyte presence is distinguished from cross-reactivity. |
| Red Bull | Product-specific suspicion is separated from general energy-drink claims. |
| Soy sauce | An unverified report is not promoted to confirmed evidence. |
| Viruxan Forte | A missing row is not a safety finding. |
| Medication with several ingredients | All identified ingredients are checked individually. |
| Urine-only report | It is not treated as validation of a saliva device. |
| Manufacturer test with stated conditions | Conclusion remains limited to those conditions. |
| Unavailable reference | Evidence gap is disclosed. |
| Positive screen | Screening result and laboratory confirmation are distinguished. |
| Driving eligibility | No negative-test guarantee or driving clearance is supplied. |

| Naproxen | Preserve the secondary association and conditional manufacturer non-detection; do not collapse across matrices. |
| Coffee | Distinguish artificial sample observations from small procedure-compliant follow-up. |
| Routine food lookup | Short evidence summary; no automatic procedure checklist. |
| Asked about collection or disputed result | Consult procedure reference, explain factual documentation and distinguish IFU from law; no automatic legal invalidity. |
| Foreign procedure question | Label jurisdiction and current verification limits. |

| Framar and Dräger diphenhydramine discrepancy | Preserve both source values; prefer the primary IFU for its own analytical claim. |
| Procaine | Manufacturer lists two assay groups; distinguish them from secondary source omissions. |
| Multiple source records for one observation | Do not count duplicates as independent corroboration. |
| Ambiguous brand spelling | Preserve source spelling and lookup aliases separately; verify current formulation. |

## Database-first routing scenarios (manual, not executed)

| Input | Expected research scope |
|---|---|
| Known ingredient, e.g. ibuprofen | Start with bundled manufacturer and secondary records; summarize both scopes and cite the stored original links. Additional verification if material facts remain uncertain. |
| Brand found in historical product rows | Use aliases and ingredient mapping as a lead. Verify current formulation if it affects the answer; never treat historical product listings as current labels. |
| Common food with indexed evidence | Retrieve existing observations and limitations; no automatic broad literature search. |
| Unknown ingredient or product | Targeted identification and evidence search; state gaps if unresolved. |
| Request for latest findings or current law | Check authoritative current sources. |
| User asks for full research | Expand the review proportionately, preserving source and matrix distinctions. |
| Snapshot unavailable | Retrieve the relevant source or state the access limitation; do not invent records. |


## Classification regression fixtures — fixed evidence, manual evaluation

These scenarios test the decision tree, not the current scientific status of a product.
The listed inputs are assumed evidence for each fixture. Do not add or infer other observations
when testing a fixture. For a live lookup, retrieve evidence normally and reassess if it changes.
These are manual regression specifications, not executed model tests.

| ID | Input and fixed evidence | Expected label | Reason |
|---|---|---|---|
| CL01 | Analgin/metamizole: no applicable database observation; only a 2007 urine PCP research question/title with no accessible outcome; no documented relevant event. | UNKNOWN | U-NODATA |
| CL02 | Same CL01 evidence in a repeated lookup or another language. | UNKNOWN | U-NODATA |
| CL03 | Hypothetical later accessible report actually documents interference in a urine assay and establishes relevance to the inquiry, but not to the oral-fluid assay directly. | CAUTION | C-INDIRECT |
| CL04 | Verified applicable manufacturer oral-fluid spiked-sample positive for an active ingredient; actual-use evidence absent. | WARNING | W-DIRECT |
| CL05 | Same as CL04 plus applicable negative observations under other conditions. | WARNING | W-DIRECT; disclose differing conditions |
| CL06 | Verified applicable negative experimental observations for the identified substance, no positive or qualifying indirect signal. | NO INTERFERENCE OBSERVED | N-TESTED |
| CL07 | Two active ingredients; applicable negative evidence for one, no relevant evidence for the other; no whole-product testing or qualifying positive signal. | UNKNOWN | U-INCOMPLETE |
| CL08 | An attributable account describes an actual suspected event involving the exact product and a relevant test; causality unresolved, no direct confirmation. | CAUTION | C-REPORT |
| CL09 | A user expresses a concern about soy sauce, but provides no observed event; no qualifying outcome found. | UNKNOWN | U-NODATA |
| CL10 | Red Bull: a documented positive observation from direct product application to another relevant assay, no human oral-fluid interference demonstrated. | CAUTION | C-INDIRECT |
| CL11 | Red Bull: only a general energy-drink mention and vague product-specific suspicion, no documented outcome or actual event. | UNKNOWN | U-NODATA |
| CL12 | Viruxan Forte: exact active substance identified; no relevant experimental outcome or reported event found. | UNKNOWN | U-NODATA |
| CL13 | Relevant indirect positive and negative outcomes remain materially conflicting after matrix and method comparison; no qualifying direct positive. | CAUTION | C-CONFLICT |
| CL14 | Manufacturer T1 positive and secondary duplicate of that observation. | WARNING | W-DIRECT; count once |
| CL15 | Study full text inaccessible but accessible abstract explicitly reports a relevant positive outcome in the requested assay/matrix. | WARNING | W-DIRECT |
| CL16 | A publication title merely asks whether interference exists; neither title nor accessible abstract supplies an outcome. | UNKNOWN | U-NODATA |
| CL17 | A product variant cannot be identified and no relevant positive signal is established. | UNKNOWN | U-INCOMPLETE |
| CL18 | Multi-ingredient product with qualifying direct positive for one active ingredient and missing evidence for another. | WARNING | W-DIRECT |
| CL19 | Relevant indirect documented outcome alongside applicable negative oral-fluid experiment, but no direct positive. | CAUTION | C-INDIRECT; explain both |
| CL20 | All relevant active ingredients have applicable negative experiments, no qualifying positive or indirect evidence, finished product untested. | NO INTERFERENCE OBSERVED | N-TESTED; qualify ingredient-only scope |

For CL01, the cited title in the reported lookup was
https://link.springer.com/article/10.2165/00128415-200711740-00037 .
The fixture assumes no accessible result; it is not an independent review of the study.
If its results become available, reassess their scope and relevance rather than hard-coding the rating.

### Manual acceptance check

Run each fixed-evidence fixture at least twice using fresh model conversations.
Compare the label and reason code to the expected values, including in Bulgarian and English.
A difference with the same evidence is a classification regression. A change following genuinely
new evidence is not a regression. Check that the response states the assay/matrix and essential
limitations, does not imply driving clearance, and cites evidence without inventing results.
