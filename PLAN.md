# Implementation Plan

## Project Structure

```
CoDesignAI/
├── CLAUDE.md
├── ARCHITECTURE.md
├── PLAN.md
├── README.md
├── .env.example
├── pyproject.toml
│
├── backend/
│   ├── __init__.py
│   ├── main.py                   # FastAPI app, CORS, lifespan
│   ├── config.py                 # pydantic-settings (env vars, API keys)
│   ├── models.py                 # Pydantic request/response models
│   │
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── state.py              # AgentState TypedDict
│   │   ├── graph.py              # LangGraph graph (nodes, edges, compile)
│   │   ├── nodes.py              # Node functions (architect, reviewer, router, etc.)
│   │   ├── prompts.py            # System/user prompt templates
│   │   └── llm.py                # LLM client factory
│   │
│   ├── memory/
│   │   ├── __init__.py
│   │   ├── base.py               # Abstract MemoryStrategy interface
│   │   ├── baseline.py           # Raw conversation history
│   │   ├── summarization.py      # (Future) Threshold-based summarization
│   │   └── structured.py         # (Future) Categorized memory
│   │
│   └── api/
│       ├── __init__.py
│       ├── routes.py             # REST endpoints
│       └── ws.py                 # WebSocket streaming endpoint
│
├── frontend/
│   ├── app.py                    # Streamlit main app
│   ├── client.py                 # WebSocket client to backend
│   └── components/
│       ├── chat_panel.py         # Agent message stream display
│       ├── topic_sidebar.py      # Topic list + progress
│       ├── config_panel.py       # Turn slider, strategy picker
│       └── question_panel.py     # Human input with suggested answers
│
├── evaluation/
│   ├── __init__.py
│   ├── judge.py                  # LLM-as-a-judge scoring
│   ├── metrics.py                # Token usage, memory growth, retention
│   └── scenarios/
│       └── example_task.yaml
│
├── outputs/                      # Generated architecture docs
│
└── tests/
    ├── test_graph.py
    ├── test_nodes.py
    ├── test_memory.py
    └── test_api.py
```

## Phases

### Phase 1: Skeleton
- [ ] Create `pyproject.toml` with dependencies (langgraph, langchain, langchain-ollama, fastapi, uvicorn, streamlit, pydantic-settings, python-dotenv)
- [ ] Create `.env.example` with required env vars
- [ ] Create `backend/config.py` with settings
- [ ] Create `backend/agents/state.py` with AgentState
- [ ] Create `backend/agents/llm.py` with LLM client factory
- [ ] Verify imports work

### Phase 2: Graph Logic
- [ ] Write prompt templates in `backend/agents/prompts.py`
- [ ] Implement all node functions in `backend/agents/nodes.py`
  - [ ] `extract_topics` — breaks user input into topics
  - [ ] `architect_node` — proposes design
  - [ ] `reviewer_node` — critiques proposal
  - [ ] `router_node` — decides next action + generates suggested answers when needed
  - [ ] `human_input_node` — calls interrupt()
  - [ ] `next_topic_node` — advances topic index
  - [ ] `generate_doc_node` — produces final markdown
- [ ] Wire up `backend/agents/graph.py` with nodes, edges, conditional routing
- [ ] Create `backend/memory/base.py` and `backend/memory/baseline.py`
- [ ] Test graph end-to-end with a script (no server)

### Phase 3: API Layer
- [ ] Create `backend/models.py` with Pydantic models
- [ ] Implement REST routes in `backend/api/routes.py`
- [ ] Implement WebSocket streaming in `backend/api/ws.py`
- [ ] Wire up `backend/main.py` with FastAPI app
- [ ] Test with wscat or Postman

### Phase 4: Frontend
- [ ] Build `frontend/client.py` — WebSocket client
- [ ] Build `frontend/components/chat_panel.py` — streaming messages per agent
- [ ] Build `frontend/components/topic_sidebar.py` — topic progress
- [ ] Build `frontend/components/config_panel.py` — turn slider, strategy picker
- [ ] Build `frontend/components/question_panel.py` — human input with suggestions
- [ ] Wire up `frontend/app.py` main layout
- [ ] End-to-end test: start session → watch agents discuss → answer questions → get doc

### Phase 5: Memory Strategies (Research)
- [ ] Implement `backend/memory/summarization.py`
- [ ] Implement `backend/memory/structured.py`
- [ ] Add strategy picker to frontend config
- [ ] Run same scenarios with each strategy

### Phase 6: Evaluation
- [ ] Define test scenarios in `evaluation/scenarios/`
- [ ] Implement `evaluation/judge.py` — LLM-as-a-judge
- [ ] Implement `evaluation/metrics.py` — token usage, memory growth, retention
- [ ] Run evaluations, collect data, analyze tradeoffs

## Testing Strategy

- `test_graph.py` — test graph execution end-to-end with mock LLM
- `test_nodes.py` — test individual node functions with fixed inputs
- `test_memory.py` — test each memory strategy's prepare_context and update
- `test_api.py` — test REST endpoints and WebSocket flow

Run tests: `pytest tests/`

## Commands

```bash
# Install dependencies
uv sync

# Run backend
uv run uvicorn backend.main:app --reload --port 8000

# Run frontend
uv run streamlit run frontend/app.py

# Run tests
uv run pytest tests/

# Tracing (set in .env)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_key
```
