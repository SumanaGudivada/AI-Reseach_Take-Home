from typing import TypedDict

from langgraph.graph import StateGraph, END

from planner import planner
from decision import decision
from executor import execute


class AgentState(TypedDict):
    alert: dict
    plan: dict
    choice: dict
    result: dict


def planner_node(state):
    plan = planner(state["alert"])
    state["plan"] = plan
    return state


def decision_node(state):
    choice = decision(state["plan"])
    state["choice"] = choice
    return state


def executor_node(state):
    result = execute(state["choice"])
    state["result"] = result
    return state


graph = StateGraph(AgentState)

graph.add_node("planner", planner_node)
graph.add_node("decision", decision_node)
graph.add_node("executor", executor_node)

graph.set_entry_point("planner")

graph.add_edge("planner", "decision")
graph.add_edge("decision", "executor")
graph.add_edge("executor", END)

app = graph.compile()