# Password storage with Argon2id

## Learning objectives

By the end of this lesson, you should be able to explain and demonstrate the following:

- Passwords must not be stored as plaintext or reversibly encrypted. Use a password hashing scheme designed to resist offline guessing.
- Read the implementation in `src/pysec/` where relevant.
- Write a test for both expected and adversarial input.

## Run the demonstration

From the repository root:

```bash
python lessons/05_password_storage/demo.py
```

## Exercise

1. Hash the same password twice and compare the outputs. Explain the random salt.
2. Add tests for an empty password and a malformed stored hash.
3. Research Argon2id parameters and explain how production systems should benchmark and tune them.

## Completion check

- [ ] I can explain the concept without reading the lesson.
- [ ] I ran the demo and predicted its output.
- [ ] I completed the exercise.
- [ ] I added or ran tests for an edge case.
- [ ] I can explain the limitations of this example.
