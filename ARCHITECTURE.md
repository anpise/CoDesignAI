# Architecture

## System Overview

CoDesignAI is a multi-agent system where Architect and Reviewer agents collaborate with a human-in-the-loop to produce software architecture documents. The user describes a system, agents discuss it topic-by-topic, and the output is a structured `.md` doc ready for a coding agent.

## Agent Graph Flow

```
                    ┌─────────────────┐
                    │  extract_topics  │
                    └────────┬────────┘
                             │
                             ▼
                    ┌────────┴────────┐
             ┌────▶│    architect     │
             │     └────────┬────────┘
             │              │
             │              ▼
             │     ┌────────┴────────┐
             │     │    reviewer     │
             │     └────────┬────────┘
             │              │
             │              ▼
             │     ┌────────┴────────┐
             │     │     router      │  (conditional edges)
             │     └───┬────┬────┬───┘
             │         │    │    │
             └─────────┘    │    └──────▶ generate_doc ──▶ END
            (continue)      │
                            ▼
                    ┌───────┴────────┐
                    │  human_input   │  ◀── interrupt()
                    └───────┬────────┘
                            │
                            └──▶ back to architect
```

A `next_topic` transition advances `current_topic_index` and loops back to architect. When all topics are done, it routes to `generate_doc`.

## Nodes

| Node | Responsibility |
|------|---------------|
| `extract_topics` | LLM call to break user's system description into 3-7 architectural topics |
| `architect` | Proposes/refines design for the current topic. Increments turn count |
| `reviewer` | Critiques proposal, surfaces tradeoffs, asks clarifying questions |
| `router` | Decides: continue discussion, ask human (with suggested answers), next topic, or generate doc |
| `human_input` | Calls `interrupt()`. Presents question + suggested answers. Resumes with user's choice |
| `next_topic` | Advances topic index, resets turn count |
| `generate_doc` | Compiles all proposals and decisions into the final `.md` architecture document |

## State Schema (Baseline)

```python
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]   # Raw conversation history (what explodes)
    topics: list[str]                         # Extracted discussion topics
    current_topic_index: int
    turn_count: int                           # Turns on current topic
    max_turns: int                            # User-configurable via slider
    current_proposal: str                     # Latest architecture text
    next_action: Literal["architect", "reviewer", "human", "next_topic", "generate_doc"]
    human_question: str | None
    suggested_answers: list[str] | None
    memory_strategy: str                      # "baseline" | "summarization" | "structured"
    memory_context: str                       # For non-baseline strategies (future)
    final_document: str
```

Key design: `messages` uses LangGraph's `add_messages` reducer (append-only). For baseline, agents read `messages` directly. For future strategies, agents read from `memory_context` instead — zero changes to graph structure required.

## Memory Strategy Interface

```python
class MemoryStrategy(ABC):
    def prepare_context(self, state: AgentState) -> str:
        """Return context string for agent prompts."""
    def update(self, state: AgentState) -> dict:
        """Return state updates after a turn (e.g., summarize, extract facts)."""
```

- **Baseline**: returns raw messages, no-op update
- **Summarization** (future): compresses older messages when threshold exceeded
- **Structured** (future): extracts Facts/Goals/Constraints/Decisions/Summaries

## Tech Stack

- **Backend**: Python, FastAPI, LangGraph, LangSmith
- **Frontend**: Streamlit (Python-native, fast to iterate for research)
- **LLM**: Local models via Ollama/LM Studio (OpenAI-compatible API), cloud APIs later
- **Streaming**: WebSocket (`/sessions/{id}/stream`) using LangGraph's `astream_events`
- **Checkpointer**: `MemorySaver` (dev) — required for `interrupt()` to work

## API

| Method | Path | Purpose |
|--------|------|---------|
| `POST` | `/sessions` | Create session with description, max_turns, memory_strategy |
| `GET` | `/sessions/{id}` | Get current state |
| `PATCH` | `/sessions/{id}/config` | Update max_turns mid-session |
| `GET` | `/sessions/{id}/document` | Get final `.md` output |
| `WS` | `/sessions/{id}/stream` | Bidirectional: server streams tokens, client sends human input |

## WebSocket Protocol

```json
// Server → Client
{"type": "token",        "node": "architect", "content": "..."}
{"type": "state",        "current_topic_index": 1, "turn_count": 3}
{"type": "human_needed", "question": "...", "suggested_answers": ["A", "B", "C"]}
{"type": "complete",     "document": "# Architecture...\n..."}

// Client → Server
{"type": "human_response", "answer": "Use PostgreSQL"}
{"type": "interrupt"}
```

## Streaming Flow

1. User starts session → `POST /sessions` → frontend opens WebSocket
2. Backend runs `graph.astream_events()` → streams tokens per node to frontend
3. Frontend renders tokens in real-time with different styling per agent
4. On `interrupt()` → backend sends question + suggestions → frontend shows input UI
5. User responds → backend calls `Command(resume=answer)` → graph continues
6. User can also voluntarily interrupt via "Interject" button at any time
7. On completion → final `.md` sent → frontend shows download button
