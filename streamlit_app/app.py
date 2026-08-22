import os

import streamlit as st

from api_client import (
    APIError,
    ask,
    check_health,
    rerank,
    retrieve,
    upload_document,
)


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Intelligent RAG Engine",
    page_icon="📚",
    layout="wide",
)


ALLOWED_EXTENSIONS = ["pdf", "docx", "txt", "md"]

DEFAULT_API_BASE_URL = os.getenv(
    "RAG_API_BASE_URL",
    "http://localhost:8000",
)


# ============================================================
# SESSION STATE
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "uploads" not in st.session_state:
    st.session_state.uploads = []


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("📚 RAG Engine")

    api_base_url = st.text_input(
        "Backend URL",
        value=DEFAULT_API_BASE_URL,
    ).rstrip("/")

    healthy = check_health(api_base_url)

    if healthy:
        st.success("Backend connected")
    else:
        st.error("Backend unreachable")
        st.caption(
            "Start it with:\n\n"
            "`uvicorn app.main:app --reload`"
        )

    st.divider()

    st.caption(
        "**Pipeline:** retrieve → rerank → grade → "
        "generate (with one query-rewrite retry on "
        "low-relevance results)."
    )

    if st.button("Clear chat history", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ============================================================
# TABS
# ============================================================

ask_tab, documents_tab, retrieval_lab_tab = st.tabs(
    ["💬 Ask", "📁 Documents", "🔍 Retrieval Lab"]
)


# ============================================================
# ASK TAB
# ============================================================

with ask_tab:

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message["role"] == "assistant" and message.get("pipeline"):

                pipeline = message["pipeline"]
                sources = message.get("sources", [])

                with st.expander("Pipeline details"):

                    retrieval_info = pipeline.get("retrieval", {})
                    documents_info = pipeline.get("documents", {})
                    grading_info = pipeline.get("grading", {})

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Retrieved",
                        documents_info.get("retrieved_count", 0),
                    )
                    col2.metric(
                        "Reranked",
                        documents_info.get("reranked_count", 0),
                    )
                    col3.metric(
                        "Rewrites used",
                        retrieval_info.get("rewrite_count", 0),
                    )

                    if retrieval_info.get("rewritten"):
                        st.write(
                            f"**Search query used:** "
                            f"{retrieval_info.get('search_query')}"
                        )

                    relevant = grading_info.get("relevant")

                    st.write(
                        f"**Relevance grade:** "
                        f"{'✅ relevant' if relevant else '⚠️ not relevant'}"
                    )

                    if grading_info.get("reason"):
                        st.caption(grading_info["reason"])

                if sources:

                    with st.expander(f"Sources ({len(sources)})"):

                        for source in sources:

                            file_name = source.get("file_name", "unknown")
                            page = source.get("page")
                            score = source.get("rerank_score")

                            label = f"**{file_name}**"

                            if page is not None:
                                label += f" — page {page}"

                            if score is not None:
                                label += f" — score {score:.3f}"

                            st.markdown(f"- {label}")

    query = st.chat_input("Ask a question about your documents...")

    if query:

        st.session_state.messages.append(
            {"role": "user", "content": query}
        )

        with st.chat_message("user"):
            st.markdown(query)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:
                    result = ask(api_base_url, query)

                    answer = result.get("answer", "")
                    pipeline = result.get("pipeline", {})
                    sources = result.get("sources", [])

                    st.markdown(answer)

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": answer,
                            "pipeline": pipeline,
                            "sources": sources,
                        }
                    )

                except APIError as error:

                    st.error(str(error))

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": f"⚠️ {error}",
                        }
                    )


# ============================================================
# DOCUMENTS TAB
# ============================================================

with documents_tab:

    st.subheader("Upload documents")

    st.caption(
        "Supported types: "
        + ", ".join(f".{ext}" for ext in ALLOWED_EXTENSIONS)
    )

    uploaded_files = st.file_uploader(
        "Choose one or more files",
        type=ALLOWED_EXTENSIONS,
        accept_multiple_files=True,
    )

    if st.button(
        "Upload & Index",
        type="primary",
        disabled=not uploaded_files,
    ):

        for uploaded_file in uploaded_files:

            with st.spinner(f"Indexing {uploaded_file.name}..."):

                try:
                    result = upload_document(
                        api_base_url,
                        filename=uploaded_file.name,
                        file_bytes=uploaded_file.getvalue(),
                        content_type=uploaded_file.type,
                    )

                    st.session_state.uploads.insert(0, result)

                    st.success(f"Indexed {uploaded_file.name}")

                except APIError as error:

                    st.error(f"{uploaded_file.name}: {error}")

    if st.session_state.uploads:

        st.divider()
        st.subheader("Indexed this session")

        st.dataframe(
            [
                {
                    "File": item.get("file_name"),
                    "Status": item.get("status"),
                    "Loaded docs": item.get("documents"),
                    "Parent chunks": item.get("parents"),
                    "Child chunks": item.get("children"),
                    "Document ID": item.get("document_id"),
                }
                for item in st.session_state.uploads
            ],
            use_container_width=True,
            hide_index=True,
        )


# ============================================================
# RETRIEVAL LAB TAB
# ============================================================

with retrieval_lab_tab:

    st.caption(
        "Inspect raw retrieval and reranking results directly, "
        "without going through the full /ask pipeline."
    )

    retrieve_col, rerank_col = st.columns(2)

    # --------------------------------------------------------
    # RAW RETRIEVAL
    # --------------------------------------------------------

    with retrieve_col:

        st.subheader("Retrieve (child chunks)")

        retrieve_query = st.text_input(
            "Query", key="retrieve_query"
        )

        retrieve_top_k = st.slider(
            "top_k", 1, 20, 5, key="retrieve_top_k"
        )

        if st.button("Retrieve", key="retrieve_button"):

            if not retrieve_query.strip():
                st.warning("Enter a query first.")
            else:
                with st.spinner("Searching..."):
                    try:
                        result = retrieve(
                            api_base_url,
                            retrieve_query,
                            top_k=retrieve_top_k,
                        )

                        for item in result.get("results", []):

                            metadata = item.get("metadata", {})
                            score = item.get("score")

                            title = metadata.get("file_name", "unknown")

                            if score is not None:
                                title += f" (score {score:.3f})"

                            with st.expander(title):
                                st.write(item.get("content", ""))
                                st.json(metadata)

                    except APIError as error:
                        st.error(str(error))

    # --------------------------------------------------------
    # RERANKED SEARCH (PARENT CONTEXT)
    # --------------------------------------------------------

    with rerank_col:

        st.subheader("Rerank (parent context)")

        rerank_query = st.text_input(
            "Query", key="rerank_query"
        )

        rerank_retrieve_k = st.slider(
            "retrieve_k", 1, 50, 20, key="rerank_retrieve_k"
        )

        rerank_top_k = st.slider(
            "top_k", 1, 20, 5, key="rerank_top_k"
        )

        if st.button("Rerank", key="rerank_button"):

            if not rerank_query.strip():
                st.warning("Enter a query first.")
            else:
                with st.spinner("Retrieving and reranking..."):
                    try:
                        result = rerank(
                            api_base_url,
                            rerank_query,
                            retrieve_k=rerank_retrieve_k,
                            top_k=rerank_top_k,
                        )

                        for item in result.get("results", []):

                            metadata = item.get("metadata", {})
                            score = item.get("rerank_score")

                            title = metadata.get("file_name", "unknown")

                            if score is not None:
                                title += f" (score {score:.3f})"

                            with st.expander(title):

                                st.write(item.get("content", ""))

                                with st.popover("Matched child chunk"):
                                    st.write(item.get("matched_child", ""))

                                st.json(metadata)

                    except APIError as error:
                        st.error(str(error))
