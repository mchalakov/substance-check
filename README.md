# Substance Check

An open-source Agent Skill for investigating unexpected positive roadside drug screens following the lawful use of medicines, foods, drinks, supplements and personal-care products. Initial focus: Bulgaria and Dräger DrugTest 5000.

## Why this skill exists

In Bulgaria, roadside drug tests are preliminary screening tools, not definitive laboratory analyses. Nevertheless, a positive screening result can have serious consequences for drivers before laboratory confirmation is available.

A 2024 dissertation abstract by Silvia Stoykova at the Military Medical Academy (VMA), covering investigations conducted between 2012 and 2021, documents discrepancies between roadside screening and laboratory results. Bulgaria's Ombudsman has also raised concerns about false-positive results and delays in laboratory testing.

Substance Check was created to make information about potential test interference accessible and verifiable. Unofficial reports are considered alongside other evidence, with their limitations clearly identified. An absence of evidence of risk does not establish an absence of risk, and unconfirmed suspicions are not presented as established facts.

## Purpose and limitations

- The skill investigates false-positive results associated with the lawful use of medicines and consumption of ordinary foods and beverages.
- It does not provide methods for evading or manipulating drug tests.
- It does not guarantee a negative test result.
- It does not replace medical or legal advice.
- It does not impose a predetermined conclusion on the agent.

## Installation and usage

```sh
npx skills add mchalakov/substance-check --skill substance-check
```

Alternatively, ask a web-enabled agent to read the skill and all relevant references from this repository. No dedicated server or API key is required by the skill itself; agent availability and web access depend on the host.

Examples: "Check Viruxan Forte" or "Is there any evidence or reported concern involving Red Bull, soy sauce or poppy seeds?"

## Sources and data

- [Skill instructions](skills/substance-check/SKILL.md)
- [Structured evidence](skills/substance-check/references/substance-index.tsv)
- [Source registry](skills/substance-check/references/sources.md)
- [Signal register](skills/substance-check/references/signal-register.md)
- [Food, beverages and oral products](skills/substance-check/references/food-and-beverages.tsv)
- [Test procedure and documentation](skills/substance-check/references/test-procedure.md) — available when specifically requested
- [Independent studies](skills/substance-check/references/independent-studies.md)
- [International practices](skills/substance-check/references/international-practices.md)
- [Audit and discrepancies](skills/substance-check/references/audit.md)
- [Independent evidence extraction](skills/substance-check/references/independent-extraction.tsv) — 243 attributed records, including manufacturer observations
- [Independent product transcription](skills/substance-check/references/independent-product-rows.tsv) — 164 original product rows
- [Extraction provenance and review](skills/substance-check/references/independent-extraction-guide.md)
- [Regression cases](skills/substance-check/references/regression-cases.md)

The four tables from [Pharmacoznanie.bg](https://pharmacoznanie.bg/false_positive_drug_test/) and the separate Framar medication list are secondary evidence, not an official safety list. The structured evidence is organized by ingredient, with source and sample-matrix limitations. Verify the exact formulation and original evidence. Source images are linked rather than redistributed.

## Additional limitations

This skill is for informational research only and does not provide clearance to drive. Do not stop or change prescribed treatment based on its findings. Appropriate confirmatory laboratory testing is necessary to interpret disputed screening results. The skill has not undergone independent expert review. No personal data should be submitted.

Contributions: see [CONTRIBUTING.md](CONTRIBUTING.md). Third-party source materials retain their own rights.
