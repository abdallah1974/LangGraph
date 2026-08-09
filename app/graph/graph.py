from langgraph.graph import (
    StateGraph,
    START,
    END,
)

from app.graph.state import RAGState

from app.graph.nodes import (
    retrieve_node,
    rerank_node,
    grade_relevance_node,
    rewrite_query_node,
    generate_node,
    no_answer_node,
    route_after_relevance,
)


def build_graph():

    graph = StateGraph(RAGState)

    # -------------------------
    # Nodes
    # -------------------------

    graph.add_node(
        "retrieve",
        retrieve_node,
    )

    graph.add_node(
        "rerank",
        rerank_node,
    )

    graph.add_node(
        "grade_relevance",
        grade_relevance_node,
    )

    graph.add_node(
        "rewrite_query",
        rewrite_query_node,
    )

    graph.add_node(
        "generate",
        generate_node,
    )

    graph.add_node(
        "no_answer",
        no_answer_node,
    )

    # -------------------------
    # Initial retrieval
    # -------------------------

    graph.add_edge(
        START,
        "retrieve",
    )

    graph.add_edge(
        "retrieve",
        "rerank",
    )

    graph.add_edge(
        "rerank",
        "grade_relevance",
    )

    # -------------------------
    # Relevance routing
    # -------------------------

    graph.add_conditional_edges(
        "grade_relevance",
        route_after_relevance,
        {
            "generate": "generate",
            "rewrite": "rewrite_query",
            "no_answer": "no_answer",
        },
    )

    # -------------------------
    # Retry retrieval
    # -------------------------

    graph.add_edge(
        "rewrite_query",
        "retrieve",
    )

    # -------------------------
    # End
    # -------------------------

    graph.add_edge(
        "generate",
        END,
    )

    graph.add_edge(
        "no_answer",
        END,
    )

    return graph.compile()


rag_graph = build_graph()