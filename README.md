# PySec — Python Security Engineering Learning Lab

A step-by-step, hands-on curriculum for learning Python with a security-engineering focus. It is designed to build toward the skills used in a Python application-security role: secure code review, API security, authentication, tenant isolation, secure dependencies, and incident response.

> **Learning format:** read one lesson, run the example, complete the exercise, run the tests, then write down the vulnerability or control you learned. Do not skip the tests.

## Who this is for

- Engineers learning Python for application and product security.
- Developers moving toward AppSec / DevSecOps.
- Learners who want practical evidence of skills rather than only course certificates.

## Prerequisites

- A computer with Python 3.11 or later and Git.
- Basic terminal usage.
- No previous cybersecurity experience is required, but the later API and cloud topics will take more time if HTTP, networking, or Linux are unfamiliar.

## Quick start

```bash
# 1. Create and activate a virtual environment
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
# .venv\Scripts\Activate.ps1

# 2. Install the project and development tools
python -m pip install --upgrade pip
pip install -e ".[dev]"

# 3. Run the tests
pytest -q

# 4. Run code-quality and security checks
ruff check .
bandit -r src
pip-audit
```

## Repository map

```text
PySec/
├── .github/workflows/ci.yml       # CI: tests, lint, Bandit, dependency audit
├── docs/                          # 12-week plan and completion rubric
├── lessons/                       # Guided lessons, runnable demos, exercises
├── src/pysec/                     # Small, testable security-focused Python modules
├── tests/                         # Automated tests for the examples and API
├── pyproject.toml
└── README.md
```

## 12-week learning sequence

| Week | Topic | Deliverable |
|---|---|---|
| 1 | Python syntax, types, variables, control flow | Parse and classify security events |
| 2 | Lists, dictionaries, sets, comprehensions | Group authentication events by source |
| 3 | Functions, exceptions, modules, logging | Build testable, well-bounded functions |
| 4 | Filesystem paths and untrusted input | Reject path traversal attempts |
| 5 | Password storage | Hash and verify passwords with Argon2id |
| 6 | SQL and injection | Use parameterized SQL queries |
| 7 | Tokens and authentication | Issue and validate short-lived JWTs safely |
| 8 | URL validation and SSRF | Apply strict outbound-host allowlists |
| 9 | Authorization and tenant isolation | Enforce tenant boundaries in service logic |
| 10 | FastAPI application security | Run and test a small multi-tenant API |
| 11 | Security tooling and CI | Run Ruff, Bandit, pip-audit, and pytest |
| 12 | Incident response and capstone | Write a threat model, incident report, and remediation plan |

The full schedule is in [`docs/learning_path.md`](docs/learning_path.md).

## Run the capstone API

```bash
export PYSEC_JWT_SECRET="replace-this-with-a-random-secret-of-at-least-32-bytes"
uvicorn pysec.api:app --reload
```

PowerShell:

```powershell
$env:PYSEC_JWT_SECRET = "replace-this-with-a-random-secret-of-at-least-32-bytes"
uvicorn pysec.api:app --reload
```

Open `http://127.0.0.1:8000/docs` for the API schema. The sample API uses in-memory demonstration data; it is not a production service.

### Demo tokens

Generate tokens locally with the helper in `src/pysec/tokens.py`. Example claims are in the tests. Never commit a real signing secret or production token.

## Important security notes

- Run exercises only on systems you own or have explicit permission to test.
- The examples are educational starting points, not a production-ready security framework.
- A string-level URL allowlist does not fully prevent SSRF. Production systems also need DNS resolution controls, protection against DNS rebinding, redirect restrictions, egress filtering, and network-level access controls.
- A resolved path check does not by itself eliminate filesystem race conditions. For sensitive file operations, use OS-level controls and avoid exposing arbitrary file access.
- The API uses in-memory storage and a shared-secret JWT example for learning. Production deployments need managed secrets, key rotation, a mature identity provider, durable storage, rate limiting, audit logging, and deployment-specific controls.

## Definition of done

A lesson is complete only when you can:

1. Explain the concept without reading the lesson.
2. Run the example and predict its output.
3. Complete the exercise without copying the demo.
4. Add at least one test for a normal case and one for an adversarial edge case.
5. Explain the control's limitations and what a production design would add.

See [`docs/assessment_rubric.md`](docs/assessment_rubric.md) for the capstone scorecard.

## References

- [Python Tutorial](https://docs.python.org/3/tutorial/)
- [Python Security Considerations](https://docs.python.org/3/library/security_warnings.html)
- [OWASP Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/)
- [OWASP API Security Top 10](https://owasp.org/www-project-api-security/)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security/)
- [Bandit](https://bandit.readthedocs.io/)
- [pip-audit](https://github.com/pypa/pip-audit)

## License

This learning project is provided under the MIT License. See [`LICENSE`](LICENSE).
