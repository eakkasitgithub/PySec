# Authorization and tenant isolation

## Learning objectives

By the end of this lesson, you should be able to explain and demonstrate the following:

- Authentication answers who the caller is. Authorization answers what the caller may do. Tenant scope must be enforced on every read and write, not just in the UI.
- Read the implementation in `src/pysec/` where relevant.
- Write a test for both expected and adversarial input.

## Run the demonstration

From the repository root:

```bash
python lessons/09_tenant_isolation/demo.py
```

## Exercise

1. Add a tenant-admin principal and prove it still cannot read another tenant.
2. Add write authorization separately from read authorization.
3. Describe how database row-level security can add a second enforcement layer.

## Completion check

- [ ] I can explain the concept without reading the lesson.
- [ ] I ran the demo and predicted its output.
- [ ] I completed the exercise.
- [ ] I added or ran tests for an edge case.
- [ ] I can explain the limitations of this example.
