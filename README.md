# Isolated Security Lab

A small, offline-friendly lab for repository secret scanning and synthetic authentication/API telemetry.

## Safety boundary
The generator creates **synthetic events only**. It makes no network requests and does not test real accounts, APIs, or systems. IP addresses use the documentation-only `192.0.2.0/24` range.

## Repository contents
- `SECURITY.md` — scope, reporting, response targets, and coordinated disclosure.
- `.gitleaks.toml` — Gitleaks defaults plus additional bearer-token/private-key patterns.
- `.pre-commit-config.yaml` — staged-change secret scan.
- `.gitignore` — excludes environment files and key files.
- `scripts/generate_logs.py` — deterministic JSONL event generator.

## Requirements
- Python 3.9+
- Git
- Gitleaks
- pre-commit (for the optional local hook)

## Generate the same sample logs every time
```bash
python scripts/generate_logs.py --seed 2026 --count 120 --output synthetic-logs.jsonl
```
Run the command again with the same seed and count; the output is identical.

## Verify the generator
```bash
python scripts/generate_logs.py --seed 7 --count 20 --output /tmp/lab-a.jsonl
python scripts/generate_logs.py --seed 7 --count 20 --output /tmp/lab-b.jsonl
python -c "from pathlib import Path; assert Path('/tmp/lab-a.jsonl').read_bytes() == Path('/tmp/lab-b.jsonl').read_bytes(); print('Determinism check passed')"
```

## Secret scanning
Install Gitleaks and run:
```bash
gitleaks detect --source . --config .gitleaks.toml --redact
```
Install the optional pre-commit hook:
```bash
python -m pip install pre-commit
pre-commit install
pre-commit run --all-files
```
The hook scans staged changes before a commit. Also enable GitHub secret scanning and push protection in repository settings where available; local hooks can be bypassed and are not a replacement for server-side protection.

## GitHub repository setup
1. Create a **public or private isolated repository** for this lab; do not reuse a production repository.
2. Push the files after the local secret scan passes.
3. In **Settings → Branches** (or Rules → Rulesets), protect the default branch:
   - Require a pull request before merging.
   - Require at least one approval (if working with collaborators).
   - Require status checks to pass before merging.
   - Require conversation resolution.
   - Block force pushes and branch deletion.
   - Restrict direct pushes to the default branch.
4. In **Settings → Code security and analysis**, enable secret scanning and push protection if available.

## Example event types
- `login_success`: normal successful authentication.
- `login_failure`: expected authentication failure (`401`).
- `api_request`: baseline API activity, including occasional ordinary `403`/`404` responses.
- `idor_probe`: a **simulated** cross-user object access attempt denied with `403`; no real IDOR test is performed.

## Suggested verification checklist
- [ ] `gitleaks detect` completes without findings.
- [ ] Pre-commit hook is installed and runs on staged changes.
- [ ] Two generator runs with the same seed produce byte-identical files.
- [ ] JSONL output parses as one JSON object per line.
- [ ] GitHub branch rules and secret-scanning settings are reviewed.

## Submission summary (edit to match your actual verification)
- Created an isolated security-lab repository with a documented scope and coordinated disclosure policy.
- Added Gitleaks rules and a pre-commit scan to help catch `.env`, private-key, and bearer-token exposure.
- Added branch-protection and GitHub secret-scanning recommendations.
- Built a seeded synthetic auth/API log generator covering normal traffic, login failures, and denied IDOR-style probes.
- Verified reproducibility by generating two files with the same seed and comparing their bytes.
