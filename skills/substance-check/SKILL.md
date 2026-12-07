---
name: substance-check
description: Research evidence about unexpected positive roadside drug screens associated with lawful medicines, foods, beverages, supplements and personal-care products, with a focus on Bulgaria and oral-fluid assays.
---

# Substance Check

This skill is an informational evidence-review workflow, not medical or legal advice. It is intended for understanding test limitations and investigating possible interference. It does not provide evasion or manipulation methods, predictions of a negative test, or clearance to drive.

## Research workflow — database first

The bundled references are a dated evidence snapshot, not an exhaustive or continuously validated safety list. For routine informational lookups, search the local files first rather than repeating a broad web literature review.

1. Identify the queried ingredient or exact product variant. For brand names, use [substance-index.tsv](references/substance-index.tsv) and [independent-product-rows.tsv](references/independent-product-rows.tsv), including Bulgarian and English spellings and aliases. Product rows are historical source listings, not proof of current composition. If composition is material and uncertain, verify the exact formulation using a current official label, leaflet, or medicines register; alternatively ask for the package ingredients.
2. Retrieve matching observations from [independent-extraction.tsv](references/independent-extraction.tsv), [substance-index.tsv](references/substance-index.tsv) and [signal-register.md](references/signal-register.md). For foods, beverages and oral products use [food-and-beverages.tsv](references/food-and-beverages.tsv) and [independent-studies.md](references/independent-studies.md). Use [sources.md](references/sources.md) and [independent-extraction-guide.md](references/independent-extraction-guide.md) for provenance, source links and review limitations.
3. For a known substance or clearly identified formulation, if the existing records adequately answer the informational question, summarize the relevant observations and cite the original source links, identifying the evidence snapshot and its limitations. Reuse previously checked source details rather than reopening every cited page. Do not describe a source as freshly checked unless it actually was.
4. Use targeted external verification when the records are missing, ambiguous, materially inconsistent, outdated for the question, or insufficient for a reliable answer; when the current formulation, assay edition, law or recent research matters; or when the user requests fresh or detailed research. A single authoritative source may resolve a narrow uncertainty. Expand the search if needed for accuracy; no fixed search limit applies. A known conflict that is adequately explained in the records does not itself require redoing an entire literature review. Respect the host's applicable verification and safety requirements.
5. Distinguish oral fluid, urine, blood, direct product application and experimental conditions. Distinguish target detection, cross-reactivity, contamination and unexplained discrepancies. An unofficial report may identify a research question, not establish causality. Negative observations apply to their tested conditions. Missing evidence is an unresolved gap, not a safety determination.
6. Present the concise evidence summary, including relevant contradictions, unknowns and sources. For disputed screening results explain appropriate confirmatory laboratory testing. Medical treatment decisions belong with a qualified healthcare professional.

## Default response format

Use the user's language. Lead with the exact product name and one evidence-based attention label. These labels describe the available evidence, not the probability of a positive result or permission to drive:

- WARNING / ПРЕДУПРЕЖДЕНИЕ: relevant direct evidence of interference or actual target detection; explain which and identify the applicable assay or matrix.
- CAUTION / ВНИМАНИЕ: a specific unresolved signal, credible indirect evidence, or materially conflicting observations. State whether the signal is unverified, and distinguish other assays or direct product application from human oral-fluid testing.
- UNKNOWN / НЕДОСТАТЪЧНО ДАННИ: insufficient relevant evidence to assess interference. Absence of reports does not establish safety.
- NO INTERFERENCE OBSERVED / НЕ Е УСТАНОВЕНА РЕАКТИВНОСТ: applicable negative experimental observations under stated conditions, not a general safety guarantee. Disclose any unresolved conflicting findings.

Default to 100–150 words or fewer: label, one or two sentence conclusion, up to three short reasons, evidence strength and key uncertainty, and direct source links. Keep essential qualifiers even when brevity is requested. Avoid a SAFE label, numeric risk estimates without supporting data, or color alone as the indicator. Offer a detailed ingredient-by-ingredient review only if requested. Research depth is proportionate to the evidence gap and the user's question.

For example, the unresolved Red Bull signal may warrant CAUTION if supported by the reviewed evidence, while clearly stating that direct application of a drink to another assay does not establish interference after consumption with DrugTest 5000. Do not assign a status merely because an example uses it; assess the evidence for the actual product and assay.

## Response formatting & visual hierarchy

Treat routine lookups as compact product-reference cards, not research articles. Use the user's language. Keep the evidence classification rules above unchanged.

### Status presentation

Display one prominent evidence status immediately below the product heading. Use a native colored status badge if supported by the host; otherwise use these portable Markdown equivalents with bold, localized labels:

- 🔴 **WARNING** — documented relevant interference or target detection.
- 🟠 **CAUTION** — indirect, conflicting, or unconfirmed evidence.
- ⚪ **UNKNOWN** — insufficient relevant evidence.
- 🟢 **NO INTERFERENCE OBSERVED** — applicable negative experimental observations under specified conditions.

For Bulgarian, use ПРЕДУПРЕЖДЕНИЕ, ВНИМАНИЕ, НЕДОСТАТЪЧНО ДАННИ, and НЕ Е УСТАНОВЕНА РЕАКТИВНОСТ respectively. Colors indicate the evidence classification, not the probability of a positive test or clearance to drive. Never use color alone or a SAFE label.

### Default layout

Render the following sections in order, omitting inapplicable sections:

1. A level-two heading with exact product name and verified strength.
2. One prominent status, using the native badge or colored Markdown fallback.
3. A direct conclusion in one or two short sentences, with the key ingredient and assay in bold where applicable.
4. A compact Markdown table for multi-ingredient products when it improves clarity. Use the columns Ingredient | Amount | Observed interference (localized). Include verified amounts only; omit the amount column if not verified. Use concise textual observations such as "Observed (laboratory)", "Not observed under tested conditions", or "No relevant data". A routine table can cover the relevant active ingredients; reserve exhaustive excipient reviews for explicit requests. For single ingredients or evidence that does not fit a table, use concise prose instead.
5. Affected screening channels, when applicable, clearly distinguishing manufacturer observations from indirect or unconfirmed reports. Do not list unaffected or speculative channels as confirmed.
6. **Evidence quality:** distinguish the strength of analytical evidence from evidence after real-world therapeutic use. State the essential limitation in a short sentence; never treat an ingredient observation as evidence for the entire product without supporting data.
7. **Sources:** compact clickable original-source links, with table/page or study identifiers when useful. Do not fabricate citations or imply fresh verification when relying on the bundled snapshot.

Use short paragraphs, bold emphasis, whitespace and standard Markdown. Avoid repeated headings, redundant explanations, generic introductions, unrelated personal remarks and closing filler. Aim for 100–150 words or fewer for routine lookups while retaining essential qualifications. Do not omit important uncertainty to meet the word target.

### Cross-platform compatibility

Do not depend on proprietary UI markup, HTML, CSS, or ANSI terminal color codes. If the interface does not support colored badges, use the exact colored-circle Markdown fallback above; do not silently replace it with an unstyled paragraph. On interfaces without table rendering, use compact ingredient lines. Native visual components are optional enhancements; plain Markdown must remain fully readable.

## Independent evidence extraction

The [independent extraction guide](references/independent-extraction-guide.md) describes the source mapping and review status for [independent-extraction.tsv](references/independent-extraction.tsv) and [independent-product-rows.tsv](references/independent-product-rows.tsv). Consult these alongside the original index for substance and brand lookups. The Dräger 2022 kit observations are text-verified against T1/T2 and sections 6 and 7.1, with visual verification pending. Other reviewer classifications, proposed corrections and secondary claims require their stated source checks. Overlapping records are not independent corroboration. Prefer the actual manufacturer's document for claims about its own assay, and distinguish source spelling from current verified product composition. Preserve the concise default response and optional procedure guidance.

## Reference versions

The public repository is https://github.com/mchalakov/substance-check. Use the bundled snapshot by default and identify its date or revision where available. Consult the current repository when an update is relevant, the local data is missing, or the user requests it; report which version was actually used. Do not imply that a bundled snapshot is current without checking. Changes to installed instructions use the host's normal update mechanism; this skill does not execute remote code or modify itself.

## Scope

Historical assay concentrations in the source dataset are research metadata, not dosage guidance or individualized detection predictions. No fixed waiting interval guarantees a particular test result. The evidence base includes manufacturer, secondary, institutional and study observations, plus attributed reviewer data. It has not been independently expert-reviewed.

## Optional procedure and comparative context

When the user specifically asks about sample collection, test validity, procedural deviations or disputing a result, consult [test-procedure.md](references/test-procedure.md). For questions about foreign procedures consult [international-practices.md](references/international-practices.md). These are separate reference topics; do not append the procedural checklist or legal context to routine product assessments unless requested. Distinguish manufacturer's instructions from applicable law and avoid assuming any procedural deviation automatically invalidates a result. The sample-quality waiting period is not a detection interval. Review status and unresolved discrepancies are recorded in [audit.md](references/audit.md).
