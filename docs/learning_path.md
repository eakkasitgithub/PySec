# PySec 12-week learning path

Plan for approximately 8–12 hours per week. If Python is new to you, repeat Weeks 1–4 until you can write and test small programs without relying on a tutorial. Do not rush the security modules.

## Weekly cadence

- **2 hours:** read the lesson and official documentation.
- **3 hours:** type, run, and modify the examples.
- **2–4 hours:** complete exercises and write pytest tests.
- **1 hour:** document what failed, why it failed, and the control that prevents it.

## Milestones

| Week | Focus | Evidence to keep |
|---|---|---|
| 1 | Python syntax and types | Short event parser and tests |
| 2 | Collections | Authentication-event aggregation |
| 3 | Functions and errors | Small, tested helper functions |
| 4 | Paths and file handling | Traversal tests and limitations note |
| 5 | Password hashing | Argon2id demo and tests |
| 6 | SQL | Parameterized query and injection regression test |
| 7 | Authentication | JWT validation tests |
| 8 | SSRF | URL-policy tests and egress design |
| 9 | Authorization | Cross-tenant access tests |
| 10 | API | Working FastAPI capstone and tests |
| 11 | Tooling | CI output, lint, SAST, and dependency report |
| 12 | Operations | Threat model, incident report, remediation backlog |

## Rules for effective practice

1. Write the test before or alongside the security fix.
2. Prefer small, readable functions over clever code.
3. Treat all client input, files, environment variables, dependency artifacts, and external service responses as untrusted.
4. Do not implement your own cryptographic algorithms. Use well-maintained libraries and standard protocols.
5. For every control, document what it does **not** protect against.
6. Keep a security notebook with the vulnerability, root cause, exploit preconditions, impact, fix, and regression test.

## Recommended progression after Week 12

- Work through PortSwigger Web Security Academy API, authentication, access-control, SSRF, and deserialization labs.
- Apply the same review process to a deliberately vulnerable application such as OWASP Juice Shop, in a local lab.
- Learn cloud IAM, container hardening, GitHub Actions security, SBOM generation, and artifact signing.
- Threat-model an LLM gateway: prompt injection, tool authorization, provider credential isolation, tenant data boundaries, and outbound network policy.
- Contribute a documentation improvement or a test-backed security fix to an open-source project, following its disclosure and contribution rules.

## Suggested references

- [Python Tutorial](https://docs.python.org/3/tutorial/)
- [Python HOWTOs](https://docs.python.org/3/howto/)
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [OWASP API Security Top 10](https://owasp.org/www-project-api-security/)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [NIST Incident Response guidance](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
