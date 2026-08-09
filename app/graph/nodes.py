import os
from functools import lru_cache

from dotenv import load_dotenv

from pydantic import BaseModel, Field

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from app.retrieval.vector_store import VectorStoreService
from app.retrieval.reranker import RerankerService


# =========================================================
# Environment
# =========================================================

load_dotenv()


# =========================================================
# Structured output for the LLM relevance grader
# =========================================================

class RelevanceGrade(BaseModel):
    relevant: bool = Field(
        description=(
            "Whether the retrieved documents contain "
            "enough relevant information to answer "
            "the user's question."
        )
    )

    reason: str = Field(
        description=(
            "A short explanation for why the documents "
            "are relevant or irrelevant."
        )
    )


# =========================================================
# Services
# =========================================================

@lru_cache(maxsize=1)
def get_vector_store():
    """
    Lazily create the vector store service.

    The service is created only when retrieval is
    actually needed.
    """

    print("Initializing vector store...")

    return VectorStoreService()


@lru_cache(maxsize=1)
def get_reranker():
    """
    Lazily create the reranker service.

    The reranker is loaded only when the graph reaches
    the reranking node.
    """

    print("Initializing reranker...")

    return RerankerService()


# =========================================================
# LLM
# =========================================================

llm = ChatOpenAI(
    model=os.getenv("COMPANY_MODEL"),
    base_url=os.getenv("COMPANY_API_BASE"),
    api_key=os.getenv("COMPANY_API_KEY"),
    temperature=0.2,
)


# =========================================================
# RETRIEVAL NODE
# =========================================================

def retrieve_node(state):

    vector_store = get_vector_store()

    # Use rewritten query if one exists.
    # Otherwise use the original user query.
    query = state.get(
        "search_query",
        state["query"],
    )

    print("\n========== RETRIEVAL ==========")
    print(f"Search query: {query}")

    documents = vector_store.similarity_search(
        query=query,
        k=20,
    )

    print(
        f"Retrieved documents: {len(documents)}"
    )

    print(
        "================================\n"
    )

    return {
        "retrieved_documents": documents
    }


# =========================================================
# RERANK NODE
# =========================================================

def rerank_node(state):

    reranker = get_reranker()

    # Use rewritten query if available.
    query = state.get(
        "search_query",
        state["query"],
    )

    documents = state.get(
        "retrieved_documents",
        [],
    )

    if not documents:

        print("No documents available for reranking.")

        return {
            "reranked_documents": []
        }

    reranked = reranker.rerank(
        query=query,
        documents=documents,
        top_k=5,
    )

    print("\n========== RERANK RESULTS ==========")

    for index, item in enumerate(
        reranked,
        start=1,
    ):

        document = item[0]
        score = item[1]

        print(
            f"\nRank: {index}"
        )

        print(
            f"Score: {float(score):.4f}"
        )

        print(
            f"Content:\n"
            f"{document.page_content[:500]}"
        )

    print(
        "\n====================================\n"
    )

    return {
        "reranked_documents": reranked
    }


# =========================================================
# LLM RELEVANCE GRADER
# =========================================================

def grade_relevance_node(state):

    # IMPORTANT:
    # The grader should evaluate the query that was
    # actually used for retrieval.
    query = state.get(
        "search_query",
        state["query"],
    )

    documents = state.get(
        "reranked_documents",
        [],
    )

    # ---------------------------------------------
    # No documents
    # ---------------------------------------------

    if not documents:

        print(
            "\n========== RELEVANCE GRADER =========="
        )

        print(
            "Relevant: False"
        )

        print(
            "Reason: No documents were retrieved."
        )

        print(
            "======================================\n"
        )

        return {
            "is_relevant": False,
            "relevance_reason": (
                "No documents were retrieved."
            ),
        }

    # ---------------------------------------------
    # Build context from top 5 documents
    # ---------------------------------------------

    context_parts = []

    for index, item in enumerate(
        documents[:5],
        start=1,
    ):

        document = item[0]

        context_parts.append(
            f"""
Document {index}:

{document.page_content}
"""
        )

    context = "\n".join(
        context_parts
    )

    # ---------------------------------------------
    # Grader prompt
    # ---------------------------------------------

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
You are a relevance grader for a RAG system.

Your task is to determine whether the retrieved
documents contain enough useful information to
answer the user's question.

Rules:

1. Judge relevance based on the user's question.
2. Consider semantic meaning, not only exact words.
3. The documents do not need to contain the exact
   wording of the question.
4. Mark relevant=True only when the documents
   contain information that can actually help
   answer the question.
5. If the documents are unrelated, mark
   relevant=False.
6. Do not answer the user's question.
7. Do not use outside knowledge.
8. Return only the structured grading result.
""",
            ),
            (
                "human",
                """
User question:

{query}

Retrieved documents:

{context}
""",
            ),
        ]
    )

    # ---------------------------------------------
    # Structured LLM grader
    # ---------------------------------------------

    grader = llm.with_structured_output(
        RelevanceGrade
    )

    chain = prompt | grader

    result = chain.invoke(
        {
            "query": query,
            "context": context,
        }
    )

    # ---------------------------------------------
    # Logging
    # ---------------------------------------------

    print(
        "\n========== RELEVANCE GRADER =========="
    )

    print(
        f"Query: {query}"
    )

    print(
        f"Relevant: {result.relevant}"
    )

    print(
        f"Reason: {result.reason}"
    )

    print(
        "======================================\n"
    )

    return {
        "is_relevant": result.relevant,
        "relevance_reason": result.reason,
    }


# =========================================================
# QUERY REWRITE NODE
# =========================================================

def rewrite_query_node(state):

    original_query = state["query"]

    rewrite_count = state.get(
        "rewrite_count",
        0,
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
You are a query rewriting component for a
document retrieval system.

Rewrite the user's question only when necessary
to improve document retrieval.

Rules:

1. Preserve the original meaning exactly.
2. Do not add information that is not present
   in the original question.
3. Do not broaden or narrow the user's intent.
4. Do not invent products, services, entities,
   locations, or requirements.
5. Preserve important keywords from the
   original question.
6. Make the query clear and suitable for
   semantic search.
7. If the original question is already clear,
   make only minimal changes.
8. Return ONLY the rewritten query.
""",
            ),
            (
                "human",
                "{query}",
            ),
        ]
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "query": original_query,
        }
    )

    rewritten_query = response.content.strip()

    print(
        "\n========== QUERY REWRITE =========="
    )

    print(
        f"Original query: {original_query}"
    )

    print(
        f"Rewritten query: {rewritten_query}"
    )

    print(
        "===================================\n"
    )

    return {
        "search_query": rewritten_query,
        "rewrite_count": rewrite_count + 1,
    }


# =========================================================
# NO ANSWER NODE
# =========================================================

def no_answer_node(state):

    reason = state.get(
        "relevance_reason",
        "The retrieved documents were not relevant.",
    )

    print(
        "\n========== NO ANSWER =========="
    )

    print(
        f"Reason: {reason}"
    )

    print(
        "===============================\n"
    )

    return {
        "answer": (
            "I couldn't find enough relevant "
            "information in the provided documents "
            "to answer your question."
        ),
        "sources": [],
    }


# =========================================================
# CONDITIONAL ROUTING
# =========================================================

def route_after_relevance(state):

    is_relevant = state.get(
        "is_relevant",
        False,
    )

    rewrite_count = state.get(
        "rewrite_count",
        0,
    )

    # ---------------------------------------------
    # Relevant → generate answer
    # ---------------------------------------------

    if is_relevant:

        return "generate"

    # ---------------------------------------------
    # Not relevant → allow one rewrite attempt
    # ---------------------------------------------

    if rewrite_count < 1:

        return "rewrite"

    # ---------------------------------------------
    # Still not relevant → no answer
    # ---------------------------------------------

    return "no_answer"


# =========================================================
# GENERATE NODE
# =========================================================

def generate_node(state):

    # IMPORTANT:
    # Always answer the ORIGINAL user question.
    #
    # search_query may have been rewritten only
    # for retrieval purposes.
    query = state["query"]

    reranked_documents = state.get(
        "reranked_documents",
        [],
    )

    if not reranked_documents:

        return {
            "answer": (
                "I couldn't find enough information "
                "in the provided documents to answer "
                "your question."
            ),
            "sources": [],
        }

    # ---------------------------------------------
    # Build final context
    # ---------------------------------------------

    context_parts = []

    sources = []

    for document, score in reranked_documents:

        context_parts.append(
            document.page_content
        )

        sources.append(
            {
                "file_name": document.metadata.get(
                    "file_name"
                ),
                "page": document.metadata.get(
                    "page"
                ),
                "chunk_id": document.metadata.get(
                    "chunk_id"
                ),
                "rerank_score": float(score),
            }
        )

    context = "\n\n---\n\n".join(
        context_parts
    )

    # ---------------------------------------------
    # Generation prompt
    # ---------------------------------------------

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
You are a helpful document-based assistant.

Answer the user's question using ONLY the
provided context.

Rules:

1. Do not use outside knowledge.
2. Do not invent facts.
3. If the answer cannot be found in the
   context, clearly say that you do not have
   enough information.
4. Give a direct and useful answer.
5. Preserve important details from the
   provided documents.

Context:

{context}
""",
            ),
            (
                "human",
                "{query}",
            ),
        ]
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "context": context,
            "query": query,
        }
    )

    print(
        "\n========== GENERATION =========="
    )

    print(
        f"Question: {query}"
    )

    print(
        "Answer generated successfully."
    )

    print(
        "================================\n"
    )

    return {
        "answer": response.content,
        "sources": sources,
    }