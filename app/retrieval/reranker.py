from typing import List, Tuple

from langchain_core.documents import Document

from app.core.models import (
    get_reranker_model,
    get_chat_model,
)


class RerankerService:

    def __init__(
        self,
        cross_encoder_top_k: int = 10,
        final_top_k: int = 5,
    ):

        # ============================================================
        # CROSS-ENCODER
        # ============================================================

        self.model = get_reranker_model()

        # ============================================================
        # LLM
        # ============================================================

        self.llm = get_chat_model()

        # ============================================================
        # CONFIGURATION
        # ============================================================

        self.cross_encoder_top_k = cross_encoder_top_k
        self.final_top_k = final_top_k

    # ================================================================
    # MAIN RERANK
    # ================================================================

    def rerank(
        self,
        query: str,
        documents: List[Document],
        top_k: int = None,
    ) -> List[Tuple[Document, float]]:

        if not documents:
            return []

        if not query:
            return []

        # ------------------------------------------------------------
        # FINAL TOP K
        # ------------------------------------------------------------

        if top_k is None:
            top_k = self.final_top_k

        # ============================================================
        # STAGE 1
        # CROSS-ENCODER RERANKING
        # ============================================================

        cross_encoder_results = (
            self._cross_encoder_rerank(
                query=query,
                documents=documents,
                top_k=self.cross_encoder_top_k,
            )
        )

        if not cross_encoder_results:
            return []

        # ============================================================
        # STAGE 2
        # LLM RERANKING
        # ============================================================

        print(
            "\nAttempting LLM reranking..."
        )

        try:

            llm_results = self._llm_rerank(
                query=query,
                documents=cross_encoder_results,
                top_k=top_k,
            )

            # --------------------------------------------------------
            # Make sure LLM actually returned results
            # --------------------------------------------------------

            if llm_results:

                return llm_results

            # --------------------------------------------------------
            # Empty LLM result
            # --------------------------------------------------------

            print(
                "\nLLM reranker returned no results."
            )

            print(
                "Falling back to Cross-Encoder."
            )

        except Exception as e:

            # ========================================================
            # LLM FAILURE
            # ========================================================

            print(
                "\n=============================================="
            )

            print(
                "LLM RERANKING FAILED"
            )

            print(
                "=============================================="
            )

            print(
                f"Error: {e}"
            )

            print(
                "\nFalling back to Cross-Encoder results."
            )

            print(
                "=============================================="
            )

        # ============================================================
        # CROSS-ENCODER FALLBACK
        # ============================================================

        return cross_encoder_results[:top_k]

    # ================================================================
    # CROSS ENCODER
    # ================================================================

    def _cross_encoder_rerank(
        self,
        query: str,
        documents: List[Document],
        top_k: int,
    ) -> List[Tuple[Document, float]]:

        if not documents:
            return []

        print(
            "\n=============================================="
        )

        print(
            "CROSS-ENCODER RERANKING"
        )

        print(
            "=============================================="
        )

        # ------------------------------------------------------------
        # CREATE QUERY / DOCUMENT PAIRS
        # ------------------------------------------------------------

        pairs = [
            [
                query,
                document.page_content,
            ]
            for document in documents
        ]

        # ------------------------------------------------------------
        # PREDICT RELEVANCE
        # ------------------------------------------------------------

        scores = self.model.predict(
            pairs
        )

        ranked_results = list(
            zip(
                documents,
                scores,
            )
        )

        # ------------------------------------------------------------
        # SORT
        # ------------------------------------------------------------

        ranked_results.sort(
            key=lambda x: float(x[1]),
            reverse=True,
        )

        # ------------------------------------------------------------
        # DEBUG
        # ------------------------------------------------------------

        print(
            f"Input documents: {len(documents)}"
        )

        print(
            f"Cross-encoder top K: {top_k}"
        )

        for index, (
            document,
            score,
        ) in enumerate(
            ranked_results[:top_k]
        ):

            print(
                f"\n[{index + 1}] "
                f"Score: {float(score):.4f}"
            )

            print(
                document.page_content[:300]
            )

        print(
            "\n=============================================="
        )

        return ranked_results[:top_k]

    # ================================================================
    # LLM RERANKER
    # ================================================================

    def _llm_rerank(
        self,
        query: str,
        documents: List[Tuple[Document, float]],
        top_k: int,
    ) -> List[Tuple[Document, float]]:

        if not documents:
            return []

        print(
            "\n=============================================="
        )

        print(
            "LLM RERANKING"
        )

        print(
            "=============================================="
        )

        # ------------------------------------------------------------
        # PREPARE DOCUMENTS
        # ------------------------------------------------------------

        candidates = []

        for index, (
            document,
            cross_score,
        ) in enumerate(documents):

            candidates.append(
                f"""
DOCUMENT {index + 1}

Cross Encoder Score:
{float(cross_score):.4f}

Content:
{document.page_content}
"""
            )

        candidates_text = "\n".join(
            candidates
        )

        # ============================================================
        # LLM PROMPT
        # ============================================================

        prompt = f"""
You are a document relevance reranker.

Your task is to rank the provided documents
according to how useful they are for answering
the user's query.

USER QUERY:
{query}

DOCUMENTS:
{candidates_text}

For every document, assign a relevance score
between 0 and 10.

Scoring:

10 = Directly answers the query.
8-9 = Highly relevant and contains useful information.
6-7 = Relevant but incomplete.
4-5 = Somewhat related.
2-3 = Weakly related.
0-1 = Irrelevant.

Return ONLY valid JSON.

Format:

{{
    "results": [
        {{
            "document_index": 1,
            "score": 9
        }},
        {{
            "document_index": 2,
            "score": 6
        }}
    ]
}}
"""

        # ============================================================
        # CALL LLM
        # ============================================================

        # IMPORTANT:
        # Do NOT catch the exception here.
        #
        # If the LLM fails with:
        #
        # - 504
        # - timeout
        # - connection error
        # - API error
        #
        # the exception goes back to rerank()
        #
        # rerank() will then use the Cross-Encoder fallback.

        response = self.llm.invoke(
            prompt
        )

        # ============================================================
        # PARSE RESPONSE
        # ============================================================

        import json

        content = response.content

        parsed = json.loads(
            content
        )

        llm_scores = parsed.get(
            "results",
            []
        )

        if not llm_scores:

            raise ValueError(
                "LLM returned an empty results list."
            )

        # ============================================================
        # MAP SCORES TO DOCUMENTS
        # ============================================================

        reranked = []

        for item in llm_scores:

            try:

                document_index = int(
                    item[
                        "document_index"
                    ]
                )

                llm_score = float(
                    item[
                        "score"
                    ]
                )

                # ----------------------------------------------------
                # DOCUMENT INDEX IS 1-BASED
                # ----------------------------------------------------

                if (
                    document_index < 1
                    or
                    document_index > len(
                        documents
                    )
                ):
                    continue

                document, cross_score = (
                    documents[
                        document_index - 1
                    ]
                )

                # ----------------------------------------------------
                # NORMALIZE LLM SCORE
                # ----------------------------------------------------
                #
                # 0 - 10
                #
                # becomes
                #
                # 0 - 1
                #
                # ----------------------------------------------------

                normalized_llm_score = (
                    llm_score / 10.0
                )

                reranked.append(
                    (
                        document,
                        normalized_llm_score,
                    )
                )

            except (
                KeyError,
                TypeError,
                ValueError,
                IndexError,
            ):

                continue

        # ============================================================
        # VALIDATE RESULT
        # ============================================================

        if not reranked:

            raise ValueError(
                "LLM returned no valid reranked documents."
            )

        # ============================================================
        # SORT
        # ============================================================

        reranked.sort(
            key=lambda x: float(x[1]),
            reverse=True,
        )

        # ============================================================
        # DEBUG
        # ============================================================

        print(
            f"\nLLM candidates: {len(documents)}"
        )

        print(
            f"Final documents: "
            f"{min(top_k, len(reranked))}"
        )

        for index, (
            document,
            score,
        ) in enumerate(
            reranked[:top_k]
        ):

            print(
                f"\n[{index + 1}] "
                f"LLM Score: {score:.4f}"
            )

            print(
                document.page_content[:300]
            )

        print(
            "\n=============================================="
        )

        return reranked[:top_k]
