# =============================================================================
# 01_basic_graph.py — LangGraph Fundamentals
# =============================================================================
# Demonstrates the core LangGraph concepts:
#   - TypedDict state definition
#   - StateGraph construction
#   - Node functions
#   - Edge wiring (linear and conditional)
#   - Graph compilation and invocation
#
# Run:
#   docker compose run app python src/01_basic_graph.py
# =============================================================================

from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END


# -----------------------------------------------------------------------------
# State Definition
# -----------------------------------------------------------------------------
# LangGraph passes a shared "state" dict through every node.
# TypedDict gives us schema + IDE autocomplete without runtime overhead.
# In production graphs, this grows to hold messages, tool results, metadata.

class AgentState(TypedDict):
    input: str
    category: str       # Routing decision
    result: str


# -----------------------------------------------------------------------------
# Nodes
# -----------------------------------------------------------------------------
# Each node is a plain Python function: (state) -> partial state update dict.
# LangGraph merges the returned dict into the current state automatically.

def classify_input(state: AgentState) -> dict:
    """
    Classify the user input into a category.
    In a real agent, this would call an LLM.
    Here we use simple keyword matching to keep the POC dependency-free.
    """
    text = state["input"].lower()

    if any(kw in text for kw in ["kafka", "stream", "event", "topic", "consumer"]):
        category = "streaming"
    elif any(kw in text for kw in ["rag", "document", "vector", "retrieval", "embed"]):
        category = "rag"
    elif any(kw in text for kw in ["sql", "query", "postgres", "database", "rds"]):
        category = "data"
    else:
        category = "general"

    print(f"[classify_input] '{state['input']}' → category: {category}")
    return {"category": category}


def handle_streaming(state: AgentState) -> dict:
    result = f"Streaming handler: routing '{state['input']}' to Kafka/event-driven processing pipeline."
    print(f"[handle_streaming] {result}")
    return {"result": result}


def handle_rag(state: AgentState) -> dict:
    result = f"RAG handler: querying vector store for '{state['input']}' — chunking → embedding → retrieval → generation."
    print(f"[handle_rag] {result}")
    return {"result": result}


def handle_data(state: AgentState) -> dict:
    result = f"Data handler: translating '{state['input']}' into SQL query against RDS/PostgreSQL."
    print(f"[handle_data] {result}")
    return {"result": result}


def handle_general(state: AgentState) -> dict:
    result = f"General handler: processing '{state['input']}' with default LLM response."
    print(f"[handle_general] {result}")
    return {"result": result}


def format_output(state: AgentState) -> dict:
    """Final node — formats and returns the result."""
    formatted = f"\n=== Final Result ===\nCategory : {state['category']}\nResponse : {state['result']}\n"
    print(formatted)
    return {"result": formatted}


# -----------------------------------------------------------------------------
# Routing Function
# -----------------------------------------------------------------------------
# Conditional edges use a function that returns the name of the next node.
# This is how LangGraph implements branching — no if/else spaghetti in nodes.

def route_by_category(state: AgentState) -> Literal["handle_streaming", "handle_rag", "handle_data", "handle_general"]:
    return f"handle_{state['category']}"


# -----------------------------------------------------------------------------
# Graph Construction
# -----------------------------------------------------------------------------

def build_graph() -> StateGraph:
    graph = StateGraph(AgentState)

    # Register nodes
    graph.add_node("classify_input", classify_input)
    graph.add_node("handle_streaming", handle_streaming)
    graph.add_node("handle_rag", handle_rag)
    graph.add_node("handle_data", handle_data)
    graph.add_node("handle_general", handle_general)
    graph.add_node("format_output", format_output)

    # Entry point
    graph.add_edge(START, "classify_input")

    # Conditional branching after classification
    graph.add_conditional_edges(
        "classify_input",
        route_by_category,
        {
            "handle_streaming": "handle_streaming",
            "handle_rag": "handle_rag",
            "handle_data": "handle_data",
            "handle_general": "handle_general",
        }
    )

    # All handlers converge to format_output → END
    for handler in ["handle_streaming", "handle_rag", "handle_data", "handle_general"]:
        graph.add_edge(handler, "format_output")

    graph.add_edge("format_output", END)

    return graph.compile()


# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    app = build_graph()

    test_inputs = [
        "How do I configure a Kafka consumer group?",
        "Retrieve documents from the SharePoint vector index",
        "Run a SQL query on the RDS replica",
        "What is the weather today?",
    ]

    for user_input in test_inputs:
        print(f"\n{'='*60}")
        print(f"Input: {user_input}")
        print('='*60)
        result = app.invoke({"input": user_input, "category": "", "result": ""})
