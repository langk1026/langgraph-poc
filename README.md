# LangGraph POC

Exploring **LangGraph** — a framework for building stateful, multi-agent workflows using graph-based LLM orchestration.

## Background

I've built production RAG systems before — chunking, vector indexing, multi-source retrieval (SharePoint, GitLab Enterprise, Freshdesk), Django backend, Streamlit frontend. LangGraph is the next step: moving from linear RAG pipelines to **stateful, branching agent graphs**.

## Project Structure

```
langgraph-poc/
├── src/
│   ├── 01_basic_graph.py    # Core concepts: StateGraph, nodes, conditional edges
│   └── 02_llm_graph.py      # LLM node with message history (add_messages reducer)
├── notebooks/               # Jupyter notebooks for interactive exploration
├── Dockerfile               # Python 3.11 slim container
├── docker-compose.yml       # App + Jupyter Lab services
├── requirements.txt
└── .env.example
```

## Quick Start

```bash
cp .env.example .env
# Add your OPENAI_API_KEY to .env

docker compose build

# Run example 1 (no API key needed — keyword-based routing)
docker compose run app python src/01_basic_graph.py

# Run example 2 (requires OPENAI_API_KEY)
docker compose run app python src/02_llm_graph.py

# Open Jupyter Lab at http://localhost:8888
docker compose up jupyter
```

## Learning Progression

| Example | Concepts Covered |
|---|---|
| `01_basic_graph.py` | StateGraph, TypedDict state, nodes, conditional edges, routing functions |
| `02_llm_graph.py` | LLM nodes, `add_messages` reducer, chat history, ChatOpenAI integration |
| _planned_ | Human-in-the-loop checkpoints |
| _planned_ | Multi-agent supervisor pattern |
| _planned_ | RL-inspired reward signals in agent loops |

## Core Concepts

### State
LangGraph passes a shared `TypedDict` state through every node. Nodes return partial updates that are merged back in.

```python
class AgentState(TypedDict):
    input: str
    category: str
    result: str
```

### Nodes
Plain Python functions: `(state) -> partial_update_dict`

### Conditional Edges
A routing function returns the name of the next node — clean branching without if/else in nodes.

```python
graph.add_conditional_edges("classify", route_fn, {
    "handle_a": "handle_a",
    "handle_b": "handle_b",
})
```

## Goals

- [x] Containerized environment (Docker + Jupyter)
- [x] Basic StateGraph with typed state and conditional routing
- [x] LLM node with message history reducer
- [ ] Human-in-the-loop checkpoints
- [ ] Multi-agent supervisor pattern
- [ ] Persistence with LangGraph checkpointers
- [ ] RL-inspired reward signals in agent decision loops

## Related Repos

- [TryRag](https://github.com/langk1026/TryRag) — production RAG with SharePoint/FastAPI/ChromaDB
- [postgresTime](https://github.com/langk1026/postgresTime) — PostgreSQL as potential agent state persistence backend
- [try-kafka-txn](https://github.com/langk1026/try-kafka-txn) — event-driven patterns applicable to agent event loops

---

*Next interest: Reinforcement Learning integration with LLMs for adaptive agent behavior.*
