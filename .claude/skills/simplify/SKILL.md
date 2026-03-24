---
name: simplify
description: Review changed code for reuse opportunities, quality issues, and unnecessary complexity. Fix any issues found.
tools: Read, Edit, Grep, Glob, Bash
---

Review recently changed code and simplify it.

## Process

1. Run `git diff` to identify changed files
2. For each changed file, look for:
   - Duplicated logic that could be extracted
   - Over-engineered abstractions for simple operations
   - Unnecessary indirection or wrapper functions
   - Dead code or unused imports
   - Overly verbose patterns that have simpler alternatives
3. Fix issues directly — don't just report them

## Rules

- Only simplify code that was recently changed, not the entire codebase
- Keep changes minimal and focused
- Don't break existing tests
- Run `pytest tests/` after changes to verify
