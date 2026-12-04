# placement-ztcg-internship

An isolated security engineering lab demonstrating repository secret hygiene,
coordinated vulnerability disclosure, and deterministic synthetic telemetry.

## Contents
- `.gitignore`: excludes environment files, private keys, local databases,
  generated logs, and common development artifacts.
- `.gitleaks.toml`: extends Gitleaks defaults with Bearer-token and private-key
  detection.
- `.pre-commit-config.yaml`: runs Gitleaks before commits with pre-commit.
- `scripts/pre-push-secret-scan.sh`: optional local push-time scan.
- `SECURITY.md`: scope, private reporting, response targets, and disclosure.
- `src/generate_logs.py`: seeded JSONL auth/API event generator.
- `tests/`: reproducibility and event-coverage checks.

## Requirements
- Python 3.10+
- Git
- Gitleaks
- Optional: pre-commit

## Generate logs
From the repository root:

```bash
python -m src.generate_logs --seed 42 --count 300 --output output/security-events.jsonl
```

The default start time is fixed and randomness is seeded. Identical arguments
produce byte-for-byte identical output.

```bash
python -m src.generate_logs --seed 7 --count 500 --output output/events-seed-7.jsonl
```

Each JSONL record includes timestamp, event ID/type, source IP, user, resource,
HTTP method, status, outcome, user agent, and details. Event categories include
normal login/API traffic, failed authentication, authorization-denied
IDOR-style object probes, and rate limiting. All data is synthetic; no network
requests are made.

## Verify

```bash
python -m unittest discover -s tests -v
gitleaks detect --source . --config .gitleaks.toml --redact --no-banner
```

Optional pre-commit installation:

```bash
pip install pre-commit
pre-commit install
pre-commit run --all-files
```

Optional local push hook:

```bash
cp scripts/pre-push-secret-scan.sh .git/hooks/pre-push
chmod +x .git/hooks/pre-push
```

The hook requires Gitleaks. Git hooks are local to a clone and are not
automatically distributed; use CI and branch protection too.

## GitHub branch protection recommendations
In **Settings → Branches** (or repository rulesets), protect `main`:
1. Require pull requests before merging.
2. Require at least one approval where practical.
3. Require status checks, including the Gitleaks workflow, to pass.
4. Require conversation resolution.
5. Block force pushes and branch deletion.
6. Restrict direct pushes to trusted maintainers.
7. Limit administrator bypasses.

Enable GitHub secret scanning and push protection if available for the
repository visibility and plan. These complement, rather than replace, Gitleaks.

## Safety
For authorized local learning only. This project creates synthetic telemetry
and does not scan, attack, or authenticate to external systems. See
[SECURITY.md](SECURITY.md).
