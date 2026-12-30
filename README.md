# DevSecOps Learning

My hands-on path from Linux basics to a secure CI/CD pipeline, with notes, practice tasks and small Python security tools.

## Roadmap

Work through the folders in order. Each has a checklist, a practice task and space for notes.

| # | Module | Focus |
|---|--------|-------|
| 01 | [Linux and Git](01-linux-git/) | Shell, permissions, branching |
| 02 | [Python for DevSecOps](02-python-for-devsecops/) | Automation, APIs, testing |
| 03 | [CI/CD](03-ci-cd/) | GitHub Actions, pipeline secrets |
| 04 | [Containers](04-containers/) | Docker, image scanning |
| 05 | [Kubernetes](05-kubernetes/) | RBAC, network policies |
| 06 | [Infrastructure as code](06-infrastructure-as-code/) | Terraform, IaC scanning |
| 07 | [Cloud security](07-cloud-security/) | IAM, storage exposure |
| 08 | [Security testing](08-security-testing/) | SAST, DAST, dependencies |
| 09 | [Monitoring and response](09-monitoring-response/) | Logs, alerts, incidents |
| 10 | [Capstone](10-projects/) | End-to-end secure pipeline |

## Tools included

| Script | What it does |
|--------|--------------|
| `02-python-for-devsecops/secrets_scanner.py` | Looks for a few common secret patterns in files (not Git history) |
| `04-containers/trivy_gate.py` | Fails on HIGH or CRITICAL vulnerabilities in a Trivy JSON report |
| `07-cloud-security/s3_audit.py` | Flags S3 buckets whose bucket-level Block Public Access is not fully on |

## Getting started

Requires Python 3 and Git.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
```

## Usage

```bash
python 02-python-for-devsecops/secrets_scanner.py .

trivy image --format json -o report.json python:3.12-slim
python 04-containers/trivy_gate.py report.json

python 07-cloud-security/s3_audit.py    # needs AWS credentials
```

The scanner and gate exit with a non-zero code when they find a problem, so a pipeline can stop on it. The S3 audit only prints results. Trivy must be installed separately.

## Continuous integration

`.github/workflows/ci.yml` runs the tests and the secrets scanner on every push and pull request.

## Safety

- Never commit real passwords, tokens or keys. If you do, revoke them immediately.
- Use read-only cloud credentials for audits.
- Test only systems you own or have permission to test.
