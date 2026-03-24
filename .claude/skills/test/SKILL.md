---
name: test
description: Run tests and report failures with context.
tools: Bash, Read, Grep
---

Run the test suite and analyze failures.

## Process

1. Run `pytest tests/ -v` to see all test results
2. For failures, read the test file and the source file it tests
3. Identify root cause

## Output

For each failure:
- Test name and file
- Error message
- Root cause
- Suggested fix

If all tests pass, confirm with a summary of what was tested.
