# Build and test a secure API slice

## Learning objectives

By the end of this lesson, you should be able to explain and demonstrate the following:

- Combine token validation, request validation, role checks, and tenant scoping. Use tests that prove forbidden cross-tenant access is rejected.
- Read the implementation in `src/pysec/` where relevant.
- Write a test for both expected and adversarial input.

## Run the demonstration

From the repository root:

```bash
python lessons/10_fastapi_capstone/demo.py
```

## Exercise

1. Run `pytest -q` and inspect the API tests.
2. Add a negative test for malformed JWTs.
3. Add a new endpoint and write its authorization tests before implementing it.
4. Document which controls are absent from this in-memory teaching API.

## Completion check

- [ ] I can explain the concept without reading the lesson.
- [ ] I ran the demo and predicted its output.
- [ ] I completed the exercise.
- [ ] I added or ran tests for an edge case.
- [ ] I can explain the limitations of this example.
