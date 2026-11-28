# Collections for security event analysis

## Learning objectives

By the end of this lesson, you should be able to explain and demonstrate the following:

- Use lists for ordered events, dictionaries for records, sets for unique values, and comprehensions for concise transformations.
- Read the implementation in `src/pysec/` where relevant.
- Write a test for both expected and adversarial input.

## Run the demonstration

From the repository root:

```bash
python lessons/02_data_structures/demo.py
```

## Exercise

1. Group events by `source_ip`.
2. Count failures per IP using a dictionary.
3. Explain why a set removes duplicates but does not preserve a meaningful event order.

## Completion check

- [ ] I can explain the concept without reading the lesson.
- [ ] I ran the demo and predicted its output.
- [ ] I completed the exercise.
- [ ] I added or ran tests for an edge case.
- [ ] I can explain the limitations of this example.
