# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

CoDesignAI — multi-agent system (Architect + Reviewer + Human-in-the-loop) that collaboratively designs software architectures. Research project studying how structured memory management strategies affect multi-agent performance in long-horizon tasks.

## Tech Stack

Python · LangGraph · FastAPI · WebSocket · Streamlit · LangSmith · Local LLMs (Ollama/LM Studio)

## Commands

```bash
uv sync                                           # install deps
uv run uvicorn backend.main:app --reload --port 8000  # backend
uv run streamlit run frontend/app.py              # frontend
uv run pytest tests/                              # tests
uv run pytest tests/test_nodes.py -k "test_architect" # single test
```

## Architecture

See [ARCHITECTURE.md](ARCHITECTURE.md) for graph flow, state schema, API design, and WebSocket protocol.
See [PLAN.md](PLAN.md) for project structure and implementation phases.

## Key Conventions

- Memory strategies are swappable via `MemoryStrategy` interface in `backend/memory/`
- Baseline (raw history) is built first; summarization and structured strategies added later
- All node functions live in `backend/agents/nodes.py`, prompts in `prompts.py`
- State uses LangGraph's `add_messages` reducer — nodes return new messages, never overwrite
- WebSocket streams tokens per-node; frontend distinguishes agents by node name

## Rules

- Never write code without being explicitly asked to do so
