# Functions, exceptions, and clear boundaries

## Learning objectives

By the end of this lesson, you should be able to explain and demonstrate the following:

- Write small pure functions, use explicit exceptions for invalid input, and avoid catching every exception indiscriminately.
- Read the implementation in `src/pysec/` where relevant.
- Write a test for both expected and adversarial input.

## Run the demonstration

From the repository root:

```bash
python lessons/03_functions_and_errors/demo.py
```

## Exercise

1. Write `normalize_username(value)` that strips whitespace and rejects empty values.
2. Add unit tests for `None`, `""`, and a normal username.
3. Explain why `except Exception: pass` is dangerous in security-sensitive code.

## Completion check

- [ ] I can explain the concept without reading the lesson.
- [ ] I ran the demo and predicted its output.
- [ ] I completed the exercise.
- [ ] I added or ran tests for an edge case.
- [ ] I can explain the limitations of this example.
