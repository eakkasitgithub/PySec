# Filesystem access and path traversal

## Learning objectives

By the end of this lesson, you should be able to explain and demonstrate the following:

- Treat filenames from users as untrusted input. Resolve paths and enforce a designated root. Understand symlinks and race-condition limitations.
- Read the implementation in `src/pysec/` where relevant.
- Write a test for both expected and adversarial input.

## Run the demonstration

From the repository root:

```bash
python lessons/04_files_and_paths/demo.py
```

## Exercise

1. Add tests for `../secret.txt`, an absolute path, and a valid nested path.
2. Create a symlink inside the root that points outside it and test the behavior on your OS.
3. Document why canonical path validation alone does not eliminate TOCTOU races.

## Completion check

- [ ] I can explain the concept without reading the lesson.
- [ ] I ran the demo and predicted its output.
- [ ] I completed the exercise.
- [ ] I added or ran tests for an edge case.
- [ ] I can explain the limitations of this example.
