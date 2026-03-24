---
name: review
description: Review code changes for bugs, security issues, and alignment with project architecture.
tools: Read, Grep, Glob, Bash
---

Review recent code changes against CoDesignAI's architecture and conventions.

## Process

1. Run `git diff` to see changes
2. Read each modified file for full context
3. Check against ARCHITECTURE.md and CLAUDE.md conventions

## Checklist

- **State schema**: Does it follow the AgentState TypedDict pattern? Are new fields using proper reducers?
- **Node functions**: Do they return partial state updates (not full overwrites)? Do they use `memory.prepare_context()` not raw `state["messages"]`?
- **Prompts**: Are they in `prompts.py`, not inline in node functions?
- **WebSocket protocol**: Do new message types follow the existing JSON format?
- **Memory strategy**: Is the code strategy-agnostic? Would it work with baseline, summarization, and structured?
- **Security**: No hardcoded API keys, no secrets in state, proper input validation at API boundary
- **Error handling**: LLM call failures handled gracefully, WebSocket disconnects handled

## Output

For each issue:
- **Severity**: Critical / Warning / Suggestion
- **Location**: file:line
- **Issue**: what's wrong
- **Fix**: specific code change
