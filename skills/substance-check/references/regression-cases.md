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
