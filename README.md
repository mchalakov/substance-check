# Substance Check

[Български — какво е Substance Check и как се инсталира](docs/README.md)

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

### Download the packaged skill

- [Download Substance Check (.skill)](https://github.com/mchalakov/substance-check/releases/latest/download/substance-check.skill) — ZIP-format Agent Skill bundle.
- [Download ZIP](https://github.com/mchalakov/substance-check/releases/latest/download/substance-check.zip) — identical package with the conventional extension for upload interfaces that require it.
- [All releases](https://github.com/mchalakov/substance-check/releases) — source revisions and SHA-256 checksums.

Each successful packaging run on the main branch publishes the complete skill folder, including its reference data. Review the source before installation. In Claude, open Plugins (Customize > Skills in the older interface) and upload the ZIP where supported. Other hosts may require a different import mechanism.

### Install directly from GitHub

For agents supported by the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add mchalakov/substance-check --skill substance-check
```

To share with an AI assistant:

> Review and install the Substance Check Agent Skill from https://github.com/mchalakov/substance-check/tree/main/skills/substance-check using your supported skill installation process, with my approval where required. If installation is unavailable, use the skill and its relevant references in this conversation and tell me that it has not been installed.

Direct source: [SKILL.md (bootstrap)](skills/substance-check/SKILL.md) · [GUIDELINES.md (research and formatting)](skills/substance-check/GUIDELINES.md).

An uploaded skill remains an installed snapshot. The stable `SKILL.md` bootstrap prefers a bundled, locally installed Python helper (`scripts/refresh_snapshot.py`) on hosts that permit Python, curl and public network access. The helper downloads the two public GitHub latest-release assets (ZIP and SHA-256 manifest) directly, without the GitHub API. It validates their consistency, reads the packaged revision and uses the bundled snapshot when current; otherwise it reads only guidelines and text references from a temporary directory. A checksum mismatch, including during publication of a new release, triggers a local fallback. It never executes downloaded code, installs anything or overwrites the skill. No GitHub login, MCP or API key is required. Hosts without these capabilities use the bundled snapshot and disclose that the update was not verified. The answer reports LIVE, CURRENT SNAPSHOT, or OFFLINE SNAPSHOT with its revision. Replace older installations once to obtain this bootstrap. Automatic reference refresh depends on host permissions; the installed helper itself is not automatically updated.

Examples: "Check Viruxan Forte" or "Is there any evidence or reported concern involving Red Bull, soy sauce or poppy seeds?"

## Sources and data

- [Stable bootstrap](skills/substance-check/SKILL.md)
- [Research and response guidelines](skills/substance-check/GUIDELINES.md)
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
