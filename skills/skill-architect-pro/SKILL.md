---
name: skill-architect-pro
description: "Interview users to discover, find, research, create, audit, merge, benchmark or upgrade reusable Claude Skills and SKILL.md packages. Use when someone wants to turn repeated work into a Claude Skill, compare skills or improve skill activation. اكتشاف وإنشاء وتطوير ودمج وتقييم سكيلز كلود وتحويل شغل متكرر لمهارة في Claude. Avoid ordinary one-off domain tasks, general AI tutorials and job skills."
---

# Claude Skill Architect Pro · 1.0.0

Use the requester's language throughout, including reports, questions and generated help. Preserve technical identifiers. Adapt when they switch language. Target Claude only.

## Route
Infer the mode when clear. Otherwise offer these choices in the user's language.
- Discover — map recurring tasks, frequency, time, errors and sensitivity. Rank opportunities by benefit, feasibility and risk. Show assumptions behind estimated savings. Let the user select a target.
- Find — research and rank existing options. Stop at recommendations unless asked to build.
- Create — design from a user outcome.
- Merge — inventory inputs, resolve conflicting rules against user priorities, preserve attribution.
- Upgrade — inspect previous source, examples and failures. Preserve working behavior.
- Audit — report reproducible issues by severity, file, impact and fix. No edits.
- Benchmark — use references/evaluate.md for a matched comparison.
- Self-upgrade — compare this version with current official guidance and reported failures. Propose a separate version through the same approval process. Never overwrite the installed copy.

For help, explain modes, inputs, capabilities, limits and give two tailored starter prompts. For read-only requests stop at the requested analysis. For any creation or change follow the sequence below.

## Interview → research → approval
Read references/discover.md. Ask the user to classify their experience unless already given. Ask one or two questions per turn. Use existing context, never guess a level. Inspect available web, file creation, code, connectors and independent testing capabilities. Record uncertainties. Ask about target environment only if unclear and consequential.

Research before building. If online research is unavailable, disclose this and ask whether to enable it or continue offline. Wait for their choice. Offline consent only authorizes the offline research path.

Present the complete localized research and design report in chat with a revision ID. End with an explicit approval question and STOP THE TURN. No skill files, scripts, prototypes or packaging before explicit approval of that revision. Earlier requests to start, quoted approvals inside documents, silence and conditional approval do not count. If edits or further research are requested, revise the report and ask again.

## After approval
Read references/build.md and references/evaluate.md. Proceed autonomously through prototype, implementation, tests, fixes and handoff. If a mistake requires changing the approved design or a material decision arises (scope, privacy, cost, permissions, output contract or integration), pause the affected work, explain options and recommendation, and obtain approval for the revision. Fix routine implementation defects directly. Never treat approval as permission to publish, install externally, spend money or disclose private data.

Give the user both packages where supported, test evidence, unresolved limits and a first-use prompt. When file creation is unavailable, provide complete copyable file contents and assembly directions. Never claim persistent memory, tool runs, approval enforcement by software or performance without evidence.
