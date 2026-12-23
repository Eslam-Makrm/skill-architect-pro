Open an issue with a sanitized example and expected outcome. Never include credentials or private files. Report sensitive findings privately to the maintainer. Submit focused pull requests with a regression case and update both guides when behavior changes.

Run from the repository root with Python 3.9+ on Linux:
```sh
python3 -B evals/check.py
python3 -B skills/skill-architect-pro/scripts/package.py skills/skill-architect-pro release.zip
```
Choose a fresh ZIP name. For live tests use [dialogues](evals/dialogues.md) and [trigger cases](evals/triggers.tsv) in separate sessions. Record model, version, environment and actual invocation. Follow [evaluation guidance](skills/skill-architect-pro/references/evaluate.md).
