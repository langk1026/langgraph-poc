# LangGraph POC

Exploring **LangGraph** — a framework for building stateful, multi-step agent workflows using graph-based LLM orchestration.

## Background

I've built production RAG systems before — chunking, vector indexing, multi-source retrieval (SharePoint, GitLab Enterprise, Freshdesk), Django backend, Streamlit frontend. LangGraph is the next step: moving from linear RAG pipelines to **stateful, branching agent graphs**.

## Goals

- Understand LangGraph's state machine and graph execution model
- Build POC workflows: simple chains → conditional branches → multi-agent coordination
- Explore how LangGraph compares to vanilla LangChain pipelines
- Lay groundwork for RL + LLM integration experiments

## Planned Explorations

- [ ] Basic StateGraph with typed state
- [ ] Conditional edges and routing logic
- [ ] Human-in-the-loop checkpoints
- [ ] Multi-agent supervisor pattern
- [ ] Persistence with LangGraph checkpointers
- [ ] RL-inspired reward signals in agent decision loops

## Prerequisites

```bash
pip install langgraph langchain-openai
```

## Related Background

- **TryRag** — production RAG with SharePoint/FastAPI/ChromaDB
- **try-kafka-txn** — event-driven patterns (applicable to agent event loops)
- **postgresTime** — PostgreSQL as a potential persistence backend for agent state

## Status

🟡 In Progress — POC and learning phase

---

*Next interest: Reinforcement Learning integration with LLMs for adaptive agent behavior.*
