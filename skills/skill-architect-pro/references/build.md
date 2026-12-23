# Engineering
After approval, version the brief and save a sanitized baseline. When possible try one representative task without the proposed skill first. Capture actual failure or friction. If a simple prompt solves it completely, report that and seek a decision if scope changes. For complex work compare a minimal design, specialized design and hybrid against identical examples. Choose the smallest effective solution. Split only when triggers, permissions or user groups differ.

## Construct
Create a fresh folder named with lowercase ASCII words separated by single hyphens, at most 64 characters. Start SKILL.md with:
---
name: example-name
description: "Describe the task, typical user wording and when to use it."
---
Replace both fields. Use a single quoted-string line for the description (double quotes, at most 1024 characters). Add localized trigger examples and near misses. Keep the main file under 500 lines when practical. Give ordered actions, decision rules, error handling, output example and acceptance checklist. Put domain methods in references, deterministic repeated computations in scripts, reusable templates in assets. Link each resource from the main file with its loading condition. Remove unused material.

Each generated skill should answer help requests in the user's language with purpose, inputs, steps, two runnable examples, limitations and recovery advice. Example: for a sales analyst, specify currency, time zone and missing values, show an expected table and require totals to reconcile.

Document optional MCP, API, Python, JS or automation dependencies, versions, permissions, data destinations and fallback. Use minimum access and runtime secret references. Review code, dependencies, hidden instructions and outbound flows before testing. Avoid platform-specific options in a portable core. For Claude Code document any optional invocation controls separately.

## Release
After evaluation stage only runtime material and required license notices. Run python3 scripts/package.py PATH_TO_SKILL NEW_OUTPUT.zip from the architect directory when available. This helper checks a narrow portable format. Review the printed inventory and inspect the ZIP. Separately archive development source, requirements mapped to files and tests, research links and licenses, failures and fixes, eval cases, test report, README and changelog. Inspect both for sensitive data, local paths, credentials and unintended files. Never include raw transcripts by default.

Claude.ai or Desktop where Skills are available: use Customize → Skills → upload the installation ZIP and enable it. Check file creation and code execution settings and workspace policy. Claude Code: extract the skill folder into ~/.claude/skills/ or project .claude/skills/ and try /example-name. Avoid replacing existing versions without approval. Give platform-specific smoke tests and identify untested environments.
