![Layered checkmark](docs/logo.svg)
# Skill Architect Pro
[العربية](README.ar.md) · [Publishing guide](docs/publish.md) · [MIT](LICENSE)

Turn a recurring workflow into a Claude Skill. The assistant asks about your experience, researches existing options, and pauses for approval before building. It can also find, audit, merge, benchmark and upgrade skills, including its own source.

## Install
![Illustrated path from release download to a new chat](docs/install.svg)

1. In **Releases**, download **skill-architect-pro.zip** under Assets. Skip GitHub’s source archives.
2. On Claude.ai or Desktop where available, open **Customize → Skills**, upload the ZIP and enable it. Check workspace permissions and code execution if unavailable.
3. Start a fresh chat. For Claude Code, extract the ZIP into ~/.claude/skills/ and invoke `/skill-architect-pro`. Back up any previous version.

For the [Skills CLI](https://github.com/vercel-labs/skills), use this command. Review the source before installing.

```sh
npx skills add Eslam-Makrm/skill-architect-pro --skill skill-architect-pro -a claude-code
```

## Try it
> I'm new to Claude. Turn my weekly sales CSV into a reusable Claude Skill. Flag missing regions and reconcile totals by currency.

Use synthetic rows such as Cairo, EGP, 120 and Giza, USD, 20. Confirm the proposal keeps currencies separate. Ask for a change before approving. Expect a revised plan and another approval request.

> Audit this SKILL.md for accidental triggers. Give me three near misses and leave the file unchanged.

The approval step is a model instruction. Web research, file generation and independent tests depend on the environment. No hosted Claude benchmark has been completed.

## Comparison
| Area | Anthropic Skill Creator | Skill Architect Pro |
|---|---|---|
| Discovery | Interview and research when useful | Explicit experience question and research report |
| Build decision | Iterative drafting and user review | Explicit revision approval before creation |
| Evaluation | Includes scripts for trigger tuning and benchmarking | Evaluation protocol, bilingual fixtures and local packaging checks |

Compare [Anthropic instructions](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) and [our instructions](skills/skill-architect-pro/SKILL.md). This describes documented behavior, with no claim of superiority. Independent project, unaffiliated with Anthropic.

[Research](SOURCES.md) · [Test status](reports/status.md) · [Contribute](CONTRIBUTING.md) · [Changes](CHANGELOG.md)
