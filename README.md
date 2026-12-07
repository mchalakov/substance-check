# Substance Check

Open-source Agent Skill for investigating unexpected positive roadside drug screens after ordinary lawful exposure to medicines, foods, drinks, supplements and personal-care products. Initial focus: Bulgaria and Dräger DrugTest 5000.

## Защо съществува този проект?

В България полевите наркотестове са скринингови, а не окончателни лабораторни анализи. Въпреки това положителен резултат може да доведе до сериозни последици за водача, преди да е получено лабораторно потвърждение. Авторефератът на ВМА от 2024 г. (Силвия Стойкова, изследвания 2012–2021 г.) документира разминавания между полеви и лабораторни резултати. Омбудсманът също поставя проблема с фалшиво положителните тестове и забавените лабораторни изследвания.

Substance Check е създаден, за да направи информацията за възможните взаимодействия достъпна и проверима. Неофициален сигнал не се игнорира; липсата на доказателства не е доказателство за липса на риск. Съмненията не се представят като установени факти.

## Цел и ограничения на проекта

- Проектът изследва фалшиво положителните резултати при законна употреба на лекарства и обичайни хранителни продукти.
- Не предоставя методи за заобикаляне или манипулиране на наркотестове.
- Не гарантира отрицателен резултат.
- Не замества медицинска или юридическа консултация.
- Не налага предварително определено заключение на агента.

## Install / използване

```sh
npx skills add mchalakov/substance-check --skill substance-check
```

Alternatively, ask a web-enabled agent to read the skill and all relevant references from this repository. No dedicated server or API key is required by the skill itself; agent availability and web access depend on the host.

Examples: „Провери Вируксан Форте“, „Има ли сигнали за Red Bull, соев сос или маково семе?“.

## Sources and data

- [Skill instructions](skills/substance-check/SKILL.md)
- [Structured evidence](skills/substance-check/references/substance-index.tsv)
- [Source registry](skills/substance-check/references/sources.md)
- [Signal register](skills/substance-check/references/signal-register.md)
- [Regression cases](skills/substance-check/references/regression-cases.md)

The four tables from [Фармакознание.бг](https://pharmacoznanie.bg/false_positive_drug_test/) and the separate Framar medication list are secondary evidence, not an official safety list. Data are reorganized by ingredient, with source and matrix limitations. Always verify the exact formulation and original evidence. The source images are linked rather than redistributed.

## Limitations

Informational research only; not medical or legal advice, a guarantee of a negative test, a driving clearance or a way to evade screening. Do not stop or change prescribed treatment based on this project. A specific laboratory confirmation is needed to interpret disputed screening results. The project is not independently expert-reviewed. No personal data should be submitted.

Contributions: see [CONTRIBUTING.md](CONTRIBUTING.md). Third-party source materials retain their own rights.
