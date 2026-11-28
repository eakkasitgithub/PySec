# Automated checks in the development workflow

## Learning objectives

By the end of this lesson, you should be able to explain and demonstrate the following:

- Use tools as a safety net, not as a substitute for manual review. Understand false positives, false negatives, dependency reachability, and triage.
- Read the implementation in `src/pysec/` where relevant.
- Write a test for both expected and adversarial input.

## Run the demonstration

From the repository root:

```bash
python lessons/11_security_tooling/demo.py
```

## Exercise

1. Run each command and save its output.
2. Introduce a harmless lint issue and confirm Ruff detects it, then fix it.
3. Review one dependency advisory and determine whether the affected code path is used.
4. Add a CI check that prevents merging when tests fail.

## Completion check

- [ ] I can explain the concept without reading the lesson.
- [ ] I ran the demo and predicted its output.
- [ ] I completed the exercise.
- [ ] I added or ran tests for an edge case.
- [ ] I can explain the limitations of this example.
