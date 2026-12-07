---
name: substance-check
description: Research evidence about unexpected positive roadside drug screens associated with lawful medicines, foods, beverages, supplements and personal-care products, with a focus on Bulgaria and oral-fluid assays.
---

# Substance Check

This skill is an informational evidence-review workflow, not medical or legal advice. It is intended for understanding test limitations and investigating possible interference. It does not provide evasion or manipulation methods, predictions of a negative test, or clearance to drive.

## Research workflow

1. Identify the exact product, formulation and ingredients from a reliable label or product information. Brand examples in the reference data are historical, not definitive formulation records.
2. Consult [substance-index.tsv](references/substance-index.tsv), [sources.md](references/sources.md), and [signal-register.md](references/signal-register.md). For food, drink and personal-care products also consult [food-and-beverages.tsv](references/food-and-beverages.tsv) and [independent-studies.md](references/independent-studies.md). For Bulgarian context see [bulgarian-evidence.md](references/bulgarian-evidence.md).
3. Review the original sources and relevant independent literature when available. Search both Bulgarian and English names, including metabolites and alternative spellings. Distinguish oral fluid, urine, blood, direct application to a test and other experimental settings.
4. Describe each relevant observation with its source, assay, sample matrix, and evidence limitations. Distinguish target detection, cross-reactivity, contamination and unexplained discrepancies. An unofficial report may identify a research question; its presence does not establish causality. A negative observation is limited to the tested conditions. Missing evidence is an unresolved gap, not a safety determination.
5. Present a concise evidence summary including conflicting findings, unknowns, and relevant sources. For disputed screening results, explain the role of appropriate confirmatory laboratory testing. Medical treatment decisions belong with a qualified healthcare professional.

## Default response format

Use the user's language. Lead with the exact product name and one evidence-based attention label. These labels describe the available evidence, not the probability of a positive result or permission to drive:

- WARNING / ПРЕДУПРЕЖДЕНИЕ: relevant direct evidence of interference or actual target detection; explain which and identify the applicable assay or matrix.
- CAUTION / ВНИМАНИЕ: a specific unresolved signal, credible indirect evidence, or materially conflicting observations. State whether the signal is unverified, and distinguish other assays or direct product application from human oral-fluid testing.
- UNKNOWN / НЕДОСТАТЪЧНО ДАННИ: insufficient relevant evidence to assess interference. Absence of reports does not establish safety.
- NO INTERFERENCE OBSERVED / НЕ Е УСТАНОВЕНА РЕАКТИВНОСТ: applicable negative experimental observations under stated conditions, not a general safety guarantee. Disclose any unresolved conflicting findings.

Default to 100–150 words or fewer: label, one or two sentence conclusion, up to three short reasons, evidence strength and key uncertainty, and direct source links. Keep essential qualifiers even when brevity is requested. Avoid a SAFE label, numeric risk estimates without supporting data, or color alone as the indicator. Offer a detailed ingredient-by-ingredient review only if requested. Research depth remains unchanged.

For example, the unresolved Red Bull signal may warrant CAUTION if supported by the reviewed evidence, while clearly stating that direct application of a drink to another assay does not establish interference after consumption with DrugTest 5000. Do not assign a status merely because an example uses it; assess the evidence for the actual product and assay.

## Independent evidence extraction

The [independent extraction guide](references/independent-extraction-guide.md) describes the source mapping and review status for [independent-extraction.tsv](references/independent-extraction.tsv) and [independent-product-rows.tsv](references/independent-product-rows.tsv). Consult these alongside the original index for substance and brand lookups. The Dräger 2022 kit observations are text-verified against T1/T2 and sections 6 and 7.1, with visual verification pending. Other reviewer classifications, proposed corrections and secondary claims require their stated source checks. Overlapping records are not independent corroboration. Prefer the actual manufacturer's document for claims about its own assay, and distinguish source spelling from current verified product composition. Preserve the concise default response and optional procedure guidance.

## Reference versions

The public repository is https://github.com/mchalakov/substance-check. When network access and user authorization permit, the current evidence snapshot may be consulted and its revision or access date reported. Local snapshots may be older. Changes to installed instructions use the host's normal update mechanism; this skill does not execute remote code or modify itself.

## Scope

Historical assay concentrations in the source dataset are research metadata, not dosage guidance or individualized detection predictions. No fixed waiting interval guarantees a particular test result. The evidence base includes manufacturer, secondary, institutional and study observations, plus attributed reviewer data. It has not been independently expert-reviewed.

## Optional procedure and comparative context

When the user specifically asks about sample collection, test validity, procedural deviations or disputing a result, consult [test-procedure.md](references/test-procedure.md). For questions about foreign procedures consult [international-practices.md](references/international-practices.md). These are separate reference topics; do not append the procedural checklist or legal context to routine product assessments unless requested. Distinguish manufacturer's instructions from applicable law and avoid assuming any procedural deviation automatically invalidates a result. The sample-quality waiting period is not a detection interval. Review status and unresolved discrepancies are recorded in [audit.md](references/audit.md).
