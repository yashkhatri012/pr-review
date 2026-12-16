from langgraph.graph import StateGraph, START, END

from app.graph.state import ReviewState


from app.graph.nodes import (
    fetch_pr_node,
    prepare_pr_node,
    security_node,
    logic_node,
    generate_report_node
)


def build_graph():

    builder = StateGraph(ReviewState)

    builder.add_node("fetch_pr", fetch_pr_node)
    builder.add_node("prepare_pr", prepare_pr_node)

    builder.add_node("security", security_node)
    builder.add_node("logic", logic_node)
    
    builder.add_node("generate_report", generate_report_node)

    builder.add_edge(START, "fetch_pr")
    builder.add_edge("fetch_pr", "prepare_pr")

    # Fan-out
    builder.add_edge("prepare_pr", "security")
    builder.add_edge("prepare_pr", "logic")
    

    # Fan-in
    builder.add_edge(
        ["security", "logic"],
        "generate_report"
    )

    builder.add_edge("generate_report", END)

    return builder.compile()