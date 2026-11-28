# PySec capstone assessment rubric

Score each item from 0 to 3: **0** = absent, **1** = incomplete, **2** = works with gaps, **3** = independently demonstrated and documented.

| Area | Evidence | Score (0–3) |
|---|---|---:|
| Python | Clear functions, typing, exceptions, and tests | |
| Input handling | Validation for malformed and adversarial input | |
| Authentication | Signature, issuer, audience, expiry, and key handling verified | |
| Authorization | Roles and tenant isolation tested on reads and writes | |
| Injection | Parameterized SQL and regression tests | |
| SSRF | Exact allowlisting plus documented DNS, redirect, and egress controls | |
| Password storage | Argon2id or another approved password hashing scheme | |
| CI / tooling | Tests, lint, SAST, and dependency audit in CI | |
| Threat model | Assets, trust boundaries, abuse cases, mitigations | |
| Incident response | Timeline, containment, recovery, and lessons learned | |

**Passing target:** at least 24/30, with no zero in authentication, authorization, input handling, or tenant isolation. This is a self-assessment, not an industry certification.
