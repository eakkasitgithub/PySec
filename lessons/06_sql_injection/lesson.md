# SQL queries and injection prevention

## Learning objectives

By the end of this lesson, you should be able to explain and demonstrate the following:

- Build SQL statements with bound parameters. Never concatenate untrusted values into SQL syntax.
- Read the implementation in `src/pysec/` where relevant.
- Write a test for both expected and adversarial input.

## Run the demonstration

From the repository root:

```bash
python lessons/06_sql_injection/demo.py
```

## Exercise

1. Add a second row and test exact lookups.
2. Pass the string `' OR 1=1 --` and verify it is treated as data.
3. Explain the difference between data values and SQL syntax.

## Completion check

- [ ] I can explain the concept without reading the lesson.
- [ ] I ran the demo and predicted its output.
- [ ] I completed the exercise.
- [ ] I added or ran tests for an edge case.
- [ ] I can explain the limitations of this example.
