# =============================================================================
# 02_llm_graph.py — LangGraph + OpenAI LLM Node
# =============================================================================
# Extends 01_basic_graph.py by replacing keyword matching with a real LLM call.
# Requires OPENAI_API_KEY in .env
#
# Run:
#   docker compose run app python src/02_llm_graph.py
# =============================================================================

import os
from typing import TypedDict, Annotated
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

load_dotenv()


# -----------------------------------------------------------------------------
# State — using add_messages reducer for chat history
# -----------------------------------------------------------------------------
# add_messages is a LangGraph built-in reducer.
# Instead of replacing state["messages"] on each update,
# it APPENDS new messages — preserving conversation history automatically.

class ChatState(TypedDict):
    messages: Annotated[list, add_messages]


# -----------------------------------------------------------------------------
# LLM Node
# -----------------------------------------------------------------------------

def chat_node(state: ChatState) -> dict:
    llm = ChatOpenAI(
        model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
        temperature=0.7
    )

    system = SystemMessage(content=(
        "You are a helpful technical assistant specializing in "
        "data engineering, AI/ML systems, and backend development."
    ))

    response = llm.invoke([system] + state["messages"])
    print(f"[chat_node] Response: {response.content[:100]}...")
    return {"messages": [response]}


# -----------------------------------------------------------------------------
# Graph
# -----------------------------------------------------------------------------

def build_chat_graph():
    graph = StateGraph(ChatState)
    graph.add_node("chat", chat_node)
    graph.add_edge(START, "chat")
    graph.add_edge("chat", END)
    return graph.compile()


if __name__ == "__main__":
    app = build_chat_graph()

    questions = [
        "What is the difference between LangChain and LangGraph?",
        "When would you use a StateGraph over a simple LLM chain?",
    ]

    for q in questions:
        print(f"\nQ: {q}")
        result = app.invoke({"messages": [HumanMessage(content=q)]})
        print(f"A: {result['messages'][-1].content}\n")
