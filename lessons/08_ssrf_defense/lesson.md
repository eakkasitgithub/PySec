# Outbound URL policy and SSRF

## Learning objectives

By the end of this lesson, you should be able to explain and demonstrate the following:

- Server-side request forgery occurs when an attacker can influence a server to make requests to unintended destinations. Prefer fixed destinations and exact hostname allowlists.
- Read the implementation in `src/pysec/` where relevant.
- Write a test for both expected and adversarial input.

## Run the demonstration

From the repository root:

```bash
python lessons/08_ssrf_defense/demo.py
```

## Exercise

1. Test HTTP, userinfo, unusual ports, hostname suffix tricks, and non-allowlisted hosts.
2. Explain why checking only the hostname string is insufficient when DNS and redirects are involved.
3. Design an egress policy that blocks loopback, link-local, private, and metadata-service addresses.

## Completion check

- [ ] I can explain the concept without reading the lesson.
- [ ] I ran the demo and predicted its output.
- [ ] I completed the exercise.
- [ ] I added or ran tests for an edge case.
- [ ] I can explain the limitations of this example.
