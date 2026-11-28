# JWT signing and validation

## Learning objectives

By the end of this lesson, you should be able to explain and demonstrate the following:

- Pin the accepted algorithm, validate issuer and audience, require claims, use short expirations, and protect signing keys.
- Read the implementation in `src/pysec/` where relevant.
- Write a test for both expected and adversarial input.

## Run the demonstration

From the repository root:

```bash
python lessons/07_jwt_auth/demo.py
```

## Exercise

1. Change the secret and verify that the token no longer validates.
2. Create an expired token in a test and assert rejection.
3. Explain why decoding a JWT without verifying its signature is not authentication.

## Completion check

- [ ] I can explain the concept without reading the lesson.
- [ ] I ran the demo and predicted its output.
- [ ] I completed the exercise.
- [ ] I added or ran tests for an edge case.
- [ ] I can explain the limitations of this example.
