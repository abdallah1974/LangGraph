# LangGraph RAG System

A production-oriented **Retrieval-Augmented Generation (RAG)** system built with **LangGraph, LangChain, FastAPI, Docling, ChromaDB, multilingual embeddings, parent-child chunking, hybrid reranking, and LLM-based relevance grading**.

The project implements a modular and explainable RAG architecture where retrieval, reranking, relevance validation, query rewriting, and answer generation are represented as nodes in a LangGraph workflow.

The system is designed to improve retrieval quality while reducing hallucinations and providing visibility into the complete RAG pipeline.

---

# Architecture

```text
                           User Query
                               │
                               ▼
                       ┌─────────────────┐
                       │   FastAPI /ask  │
                       └────────┬────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │    Retrieval    │
                       │   ChromaDB      │
                       │ Vector Search   │
                       └────────┬────────┘
                                │
                         Top 20 candidates
                                │
                                ▼
                  ┌─────────────────────────┐
                  │    Cross-Encoder        │
                  │       Reranker          │
                  └────────────┬────────────┘
                               │
                        Top 10 candidates
                               │
                               ▼
                  ┌─────────────────────────┐
                  │      LLM Reranker       │
                  │   Second-stage ranking  │
                  └────────────┬────────────┘
                               │
                         Top 5 documents
                               │
                               ▼
                  ┌─────────────────────────┐
                  │    LLM Relevance        │
                  │       Grader             │
                  └────────────┬────────────┘
                               │
                    ┌──────────┴──────────┐
                    │                     │
                Relevant              Not Relevant
                    │                     │
                    ▼                     ▼
              ┌───────────┐       ┌────────────────┐
              │ Generate  │       │ Rewrite Query  │
              │  Answer   │       └───────┬────────┘
              └─────┬─────┘               │
                    │                     ▼
                    │                 Retrieval
                    │                     │
                    │              Maximum 1 retry
                    │                     │
                    ▼                     ▼
              Final Answer          No Answer
```

---

# Features

* LangGraph-based RAG workflow
* LangChain integration
* FastAPI REST API
* Docling-based document processing
* Support for multiple document formats through Docling
* OCR processing and OCR engine comparison
* EasyOCR support
* RapidOCR support
* Tesseract OCR support
* Arabic and English OCR configuration
* Parent-child document chunking
* Semantic parent chunking
* Recursive child chunking
* Multilingual embeddings
* `multilingual-e5-small` embedding model
* ChromaDB vector storage
* Vector similarity retrieval
* Cross-encoder reranking
* LLM-based second-stage reranking
* Automatic fallback from LLM reranking to Cross-Encoder ranking
* LLM-based relevance grading
* Automatic query rewriting
* Controlled retrieval retry
* LLM answer generation
* Source tracking
* Metadata preservation
* Cached embedding and reranker models
* Configurable company LLM through environment variables
* Structured API responses
* Debugging and pipeline observability

---

# RAG Pipeline

The system follows a multi-stage RAG pipeline designed to maximize retrieval quality and prevent unsupported answers.

```text
User Query
    │
    ▼
Vector Retrieval
    │
    ▼
Cross-Encoder Reranking
    │
    ▼
LLM Reranking
    │
    ▼
LLM Relevance Grading
    │
    ├───────────────┐
    │               │
 Relevant       Not Relevant
    │               │
    ▼               ▼
 Generate       Rewrite Query
    │               │
    │               ▼
    │           Retrieval
    │               │
    │          Maximum 1 retry
    │               │
    ▼               ▼
 Answer         No Answer
```

---

# 1. Document Processing

Documents are processed using **Docling** as the primary document processing and extraction framework.

Docling is responsible for parsing supported document formats and converting their content into a structured document representation.

The ingestion pipeline can process different document types while preserving useful document metadata.

```text
Input Document
      │
      ▼
   Docling
      │
      ├── Text Extraction
      ├── Layout Processing
      ├── Table Processing
      ├── Image Extraction
      └── OCR Processing
      │
      ▼
Structured Document
```

---

# 2. OCR Processing

The project includes an OCR testing pipeline for documents containing scanned or image-based content.

The same extracted images can be processed by different OCR engines to compare their recognition quality.

Currently tested OCR engines include:

```text
Docling Extracted Images
          │
          ├──────────────► EasyOCR
          │
          ├──────────────► RapidOCR
          │
          └──────────────► Tesseract
```

The OCR comparison pipeline stores the extracted text from each engine separately.

Example output:

```text
ocr_test_output/

├── document_easyocr.md
├── document_rapidocr.md
└── document_tesseract.md
```

The OCR testing pipeline is particularly useful for evaluating **Arabic OCR quality**.

For example, EasyOCR may successfully recognize Arabic text while other engines may produce incorrect transliterations or fail to detect Arabic depending on the installed language models and configuration.

Tesseract requires the corresponding language data to be installed.

For Arabic OCR:

```text
ara
```

must be available in the Tesseract installation.

The available languages can be checked using:

```bash
python -c "import pytesseract; print(pytesseract.get_languages(config=''))"
```

---

# 3. Parent-Child Chunking

Instead of using a single chunking strategy for the entire document, the ingestion pipeline uses a **Parent-Child Chunking** architecture.

The goal is to combine:

* semantic understanding for larger parent sections
* smaller precise chunks for retrieval

The architecture is:

```text
Document
   │
   ▼
Parent Chunking
SemanticChunker
   │
   ▼
Parent Chunks
   │
   ▼
Child Chunking
RecursiveCharacterTextSplitter
   │
   ▼
Child Chunks
   │
   ▼
Embeddings
   │
   ▼
ChromaDB
```

## Parent Chunking

Parent chunks are created using `SemanticChunker`.

The semantic chunker uses embeddings to identify meaningful semantic boundaries instead of splitting purely based on character count.

Current configuration uses a percentile-based breakpoint strategy.

```text
SemanticChunker
breakpoint_threshold_type = percentile
breakpoint_threshold_amount = 60
```

This allows larger parent sections to maintain their semantic context.

## Child Chunking

Each parent chunk is further divided into smaller child chunks using:

```text
RecursiveCharacterTextSplitter
```

The child chunks are optimized for precise retrieval.

This provides a balance between:

* semantic context
* retrieval precision
* manageable chunk sizes

---

# 4. Metadata Preservation

Metadata is preserved throughout the ingestion and retrieval pipeline.

Important metadata includes:

* File name
* Page number
* Chunk ID
* Parent/child relationship
* Document source

This allows retrieved information to be traced back to its original source.

Example:

```json
{
    "file_name": "knowledge_base.pdf",
    "page": 50,
    "chunk_id": 346
}
```

---

# 5. Embeddings

The system uses a multilingual embedding model:

```text
multilingual-e5-small
```

The embedding model is used to convert both:

* document chunks
* user queries

into vector representations.

This enables semantic retrieval across multiple languages.

```text
User Query
    │
    ▼
Embedding Model
    │
    ▼
Query Vector
    │
    ▼
ChromaDB
```

The embedding model is cached so that it does not need to be repeatedly loaded during application execution.

This reduces startup overhead and avoids unnecessary model loading.

---

# 6. Vector Retrieval

The initial retrieval stage uses vector similarity search with **ChromaDB**.

The query is converted into an embedding and compared against the stored document embeddings.

The initial retrieval stage intentionally retrieves more candidates than the final answer requires.

Current configuration:

```text
ChromaDB

Top 20 documents
```

The goal is high recall at the first stage.

The reranking stages then improve precision.

```text
Query
  │
  ▼
Embedding
  │
  ▼
ChromaDB
  │
  ▼
20 candidate documents
```

---

# 7. Hybrid Reranking

The project implements a **two-stage hybrid reranking strategy**.

Instead of directly sending all retrieved documents to the LLM, the system first applies a Cross-Encoder reranker.

Then the strongest candidates can be evaluated by an LLM reranker.

```text
20 Retrieved Documents
          │
          ▼
   Cross-Encoder
          │
          ▼
   10 Candidates
          │
          ▼
     LLM Reranker
          │
          ▼
    5 Final Documents
```

This combines the strengths of both approaches.

---

# 8. Cross-Encoder Reranking

The Cross-Encoder evaluates the relationship between:

```text
User Query ↔ Document
```

Unlike embedding similarity, the Cross-Encoder directly processes the query-document pair.

For each document:

```python
[
    query,
    document.page_content
]
```

is passed to the reranker.

The model produces a relevance score.

The documents are then sorted by their scores.

Current configuration:

```text
Initial Retrieval: 20
Cross-Encoder:     10
```

The Cross-Encoder provides a fast and effective first reranking stage.

---

# 9. LLM Reranking

After Cross-Encoder reranking, the top candidates can be passed to an LLM for a second relevance evaluation.

The LLM receives:

* the user query
* candidate documents
* Cross-Encoder scores

The LLM assigns each document a relevance score between `0` and `10`.

Example:

```json
{
    "results": [
        {
            "document_index": 1,
            "score": 9
        },
        {
            "document_index": 2,
            "score": 6
        }
    ]
}
```

The LLM scores are normalized:

```text
LLM score: 0 - 10

Normalized score:

score / 10
```

The documents are then sorted according to the LLM relevance scores.

---

# 10. LLM Reranker Fallback

The LLM reranker depends on an external/API-based LLM and can therefore fail because of:

* API timeout
* gateway timeout
* malformed JSON response
* API errors
* temporary service unavailability
* invalid model response

The system therefore implements a fallback mechanism.

```text
Cross-Encoder
      │
      ▼
LLM Reranker
      │
      ├──────────────► Success
      │                    │
      │                    ▼
      │              LLM Ranked Results
      │
      └──────────────► Failure
                           │
                           ▼
                    Cross-Encoder Results
```

If LLM reranking fails, the system does **not** fail the complete RAG pipeline.

Instead, it returns the already ranked Cross-Encoder candidates.

This makes the reranking pipeline more fault tolerant.

Example:

```text
20 documents
      │
      ▼
Cross-Encoder
      │
      ▼
10 documents
      │
      ▼
LLM Reranker
      │
      X
      │
      ▼
Fallback
      │
      ▼
Cross-Encoder ranking
      │
      ▼
Final candidates
```

This also prevents a temporary LLM failure from causing the entire `/ask` request to fail.

---

# 11. LLM Relevance Grading

The **LLM reranker** and the **LLM relevance grader** serve different purposes.

### LLM Reranker

The LLM reranker answers:

> Which retrieved documents are more relevant than the others?

It produces document-level scores.

```text
Documents
    │
    ▼
LLM Reranker
    │
    ▼
Ranked Documents
```

### LLM Relevance Grader

The relevance grader answers:

> Is the retrieved context sufficient and relevant enough to answer the user's question?

It produces a routing decision.

```text
Retrieved Context
       │
       ▼
 LLM Relevance Grader
       │
       ├── Relevant
       │
       └── Not Relevant
```

These are separate stages with different responsibilities.

---

# 12. Relevance Grading

After retrieval and reranking, the selected context is evaluated by an LLM relevance grader.

Example structured result:

```json
{
    "relevant": true,
    "reason": "The retrieved documents contain information about the company's services."
}
```

If the context is relevant:

```text
Grade
  │
  ▼
Relevant
  │
  ▼
Generate Answer
```

If the context is not relevant:

```text
Grade
  │
  ▼
Not Relevant
  │
  ▼
Rewrite Query
```

---

# 13. Query Rewriting

If the retrieved context is not relevant, LangGraph can rewrite the user's query.

The objective is to preserve the original intent while improving retrieval.

Example:

```text
Original Query:

Who won the FIFA World Cup in 1986?

        ↓

Rewritten Query:

Who won the 1986 FIFA World Cup?
```

The rewritten query is then passed through the retrieval pipeline again.

```text
Rewrite Query
      │
      ▼
Vector Retrieval
      │
      ▼
Cross-Encoder
      │
      ▼
LLM Reranker
      │
      ▼
Relevance Grading
```

The system limits query rewriting to prevent infinite retrieval loops.

Current behavior:

```text
Maximum rewrite attempts: 1
```

---

# 14. Answer Generation

If the retrieved context passes the relevance grader, the LLM generates the final answer.

The generation stage uses the retrieved context as the knowledge source.

```text
Relevant Context
      │
      ▼
Answer Generation
      │
      ▼
Final Answer
```

The system is designed to answer using the provided knowledge base rather than relying on unsupported external knowledge.

If the context is insufficient after the allowed retrieval attempt, the system routes to a controlled `no_answer` state.

---

# LangGraph Workflow

The main LangGraph workflow contains the following conceptual nodes:

```text
retrieve
    │
    ▼
rerank
    │
    ▼
grade_relevance
    │
    ├──────────────► generate
    │
    ▼
rewrite_query
    │
    ▼
retrieve
    │
    ...
    │
    ▼
no_answer
```

The reranking node internally performs:

```text
Cross-Encoder
      │
      ▼
LLM Reranker
      │
      ├── Success → LLM ranking
      │
      └── Failure → Cross-Encoder fallback
```

---

# Routing Logic

```text
                    Grade Relevance
                          │
                 ┌────────┴────────┐
                 │                 │
              Relevant         Not Relevant
                 │                 │
                 ▼                 ▼
             Generate        Rewrite Query
                 │                 │
                 │                 ▼
                 │              Retrieve
                 │                 │
                 │              Rerank
                 │                 │
                 │              Grade
                 │                 │
                 │          Maximum 1 retry
                 │                 │
                 ▼                 ▼
             Answer             No Answer
```

---

# API

## Health Check

```http
GET /health
```

Example response:

```json
{
    "status": "ok"
}
```

---

# Ask

```http
POST /ask
```

Request:

```json
{
    "query": "What services does the company provide?"
}
```

Example response:

```json
{
    "question": "What services does the company provide?",
    "answer": "Horizon Tours & Travel provides a comprehensive portfolio of services...",
    "pipeline": {
        "retrieval": {
            "original_query": "What services does the company provide?",
            "search_query": "What services does the company provide?",
            "rewritten": false,
            "rewrite_count": 0
        },
        "documents": {
            "retrieved_count": 20,
            "cross_encoder_count": 10,
            "reranked_count": 5,
            "reranking_method": "llm",
            "fallback_used": false,
            "reranked": [
                {
                    "rank": 1,
                    "score": 0.9,
                    "file_name": "knowledge_base.pdf",
                    "page": 50,
                    "chunk_id": 346
                }
            ]
        },
        "grading": {
            "relevant": true,
            "reason": "The retrieved documents contain information about the company's services."
        }
    },
    "sources": []
}
```

If the LLM reranker fails, the pipeline can expose the fallback state:

```json
{
    "reranking_method": "cross_encoder",
    "fallback_used": true
}
```

The API response can therefore provide visibility into how the final ranking was produced.

---

# API Pipeline Information

The API can expose important RAG pipeline information including:

* Original query
* Search query
* Query rewriting status
* Rewrite count
* Number of retrieved documents
* Number of Cross-Encoder candidates
* Number of final reranked documents
* Reranking method
* LLM reranker fallback status
* Reranking scores
* File name
* Page number
* Chunk ID
* LLM grading result
* Grading reason
* Final answer
* Source metadata

---

# Project Structure

```text
LangGraph/
│
├── app/
│   │
│   ├── api/
│   │   └── routes/
│   │       └── ask.py
│   │
│   ├── graph/
│   │   ├── graph.py
│   │   ├── nodes.py
│   │   └── state.py
│   │
│   ├── ingestion/
│   │   ├── loaders/
│   │   │   ├── base.py
│   │   │   ├── factory.py
│   │   │   └── ...
│   │   │
│   │   ├── chunking/
│   │   │   └── ...
│   │   │
│   │   └── ocr_service.py
│   │
│   ├── retrieval/
│   │   ├── vector_store.py
│   │   └── reranker.py
│   │
│   ├── core/
│   │   └── models.py
│   │
│   └── main.py
│
├── data/
│
├── ocr_test_output/
│
├── tests/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

# Installation

Clone the repository:

```bash
git clone <your-repository-url>

cd LangGraph
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root:

```env
COMPANY_API_BASE=your_api_base
COMPANY_API_KEY=your_api_key
COMPANY_MODEL=your_model_name
```

The application uses an OpenAI-compatible API interface for the company LLM.

## Important

Never commit `.env` or API credentials to GitHub.

Use `.env.example`:

```env
COMPANY_API_BASE=
COMPANY_API_KEY=
COMPANY_MODEL=
```

---

# Running the API

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Or:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The API will be available at:

```text
http://localhost:8000
```

Swagger UI:

```text
http://localhost:8000/docs
```

---

# Testing

## Using Swagger

Open:

```text
http://localhost:8000/docs
```

Select:

```text
POST /ask
```

Use:

```json
{
    "query": "What services does the company provide?"
}
```

---

# Testing the Reranker

The reranking pipeline can be tested independently from the complete LangGraph workflow.

The test evaluates the ranking process:

```text
Retrieved Documents
        │
        ▼
Cross-Encoder
        │
        ▼
Top 10
        │
        ▼
LLM Reranker
        │
        ├── Success
        │
        └── Failure
              │
              ▼
       Cross-Encoder Fallback
        │
        ▼
Final Top 5
```

This makes it possible to compare:

* Initial vector ranking
* Cross-Encoder ranking
* LLM ranking
* Fallback behavior

---

# OCR Testing

OCR engines can be tested independently using the OCR comparison script.

The pipeline extracts images once using Docling and then passes the same images to each OCR engine.

```text
PDF
 │
 ▼
Docling
 │
 ▼
Extract Images
 │
 ├──► EasyOCR
 │
 ├──► RapidOCR
 │
 └──► Tesseract
```

The results are stored separately:

```text
ocr_test_output/
```

This allows direct comparison between OCR engines using the exact same input images.

---

# Example RAG Scenarios

## Relevant Question

Question:

```text
What services does the company provide?
```

Expected pipeline:

```text
Retrieve
   ↓
Cross-Encoder
   ↓
LLM Reranker
   ↓
Grade
   ↓
Generate
```

If the LLM reranker fails:

```text
Retrieve
   ↓
Cross-Encoder
   ↓
LLM Reranker
   X
   ↓
Fallback
   ↓
Cross-Encoder Results
   ↓
Grade
   ↓
Generate
```

---

# Poor Retrieval

Question:

```text
What is the capital of France?
```

If the knowledge base does not contain relevant information:

```text
Retrieve
   ↓
Cross-Encoder
   ↓
LLM Reranker
   ↓
Grade
   ↓
Not Relevant
   ↓
Rewrite Query
   ↓
Retrieve
   ↓
Rerank
   ↓
Grade
   ↓
Not Relevant
   ↓
No Answer
```

The system avoids generating unsupported information outside the knowledge base.

---

# Design Decisions

## Why LangGraph?

LangGraph makes the RAG workflow explicit and allows conditional execution.

Instead of a simple:

```text
Query
  ↓
Retrieval
  ↓
LLM
```

the system can make decisions:

```text
Query
  ↓
Retrieval
  ↓
Reranking
  ↓
Relevance Grading
  ↓
 ├── Relevant → Generate
 │
 └── Not Relevant → Rewrite → Retrieve
```

This makes the workflow easier to control, debug, and extend.

---

# Why Docling?

Docling provides a unified document processing layer capable of handling different document formats while preserving document structure.

It is also used in the OCR testing workflow to extract images that can then be passed to different OCR engines.

This creates a consistent input for OCR comparison.

---

# Why Parent-Child Chunking?

A single chunking strategy creates a trade-off between context and retrieval precision.

Large chunks:

```text
+ More context
- Less precise retrieval
```

Small chunks:

```text
+ Better retrieval precision
- Less surrounding context
```

Parent-child chunking addresses this by combining both approaches.

```text
Document
   │
   ▼
Semantic Parent Chunk
   │
   ├── Child Chunk
   ├── Child Chunk
   └── Child Chunk
```

Semantic parent chunks preserve meaningful context while recursive child chunks provide more precise retrieval units.

---

# Why Multilingual Embeddings?

The knowledge base can contain multilingual content.

Using:

```text
multilingual-e5-small
```

allows semantic representations to work across multiple languages rather than relying only on English-specific embeddings.

This is particularly useful when dealing with Arabic and English documents and queries.

---

# Why Vector Retrieval?

Vector retrieval finds documents based on semantic similarity instead of requiring exact keyword matches.

For example:

```text
Question:

What services does the company offer?
```

can retrieve documents containing:

```text
Corporate Services Portfolio
Business Travel Management
MICE Services
VIP Executive Travel
```

even when the exact wording differs.

---

# Why Cross-Encoder Reranking?

Vector similarity is useful for retrieving a broad candidate set, but it does not always produce the optimal ranking.

The Cross-Encoder directly evaluates:

```text
Query ↔ Document
```

and provides a stronger relevance signal.

The pipeline therefore uses:

```text
Vector Search
      ↓
20 candidates
      ↓
Cross-Encoder
      ↓
10 candidates
```

This improves retrieval precision before the more expensive LLM stage.

---

# Why LLM Reranking?

The LLM provides a second-stage semantic evaluation of the strongest Cross-Encoder candidates.

The Cross-Encoder is efficient and specialized for relevance scoring, while the LLM can use broader semantic reasoning to compare candidate documents.

The architecture therefore combines:

```text
Cross-Encoder
      ↓
Fast candidate ranking
      ↓
LLM
      ↓
Semantic refinement
```

---

# Why LLM Reranking Fallback?

An LLM depends on an external model/API and can fail because of:

* Network issues
* API timeout
* Gateway timeout
* Service unavailability
* Invalid responses
* JSON parsing errors

The Cross-Encoder ranking is therefore retained as a reliable fallback.

```text
LLM Reranking
      │
      ├── Success → LLM ranking
      │
      └── Failure → Cross-Encoder ranking
```

This improves system reliability without making the LLM a single point of failure.

---

# Why LLM Relevance Grading?

Reranking and relevance grading solve different problems.

Reranking determines:

```text
Which documents are best?
```

Relevance grading determines:

```text
Is the retrieved context sufficient to answer?
```

This additional validation layer helps prevent the generation model from producing answers when the retrieved context is insufficient.

---

# Why Query Rewriting?

Sometimes a user's query is understandable but not optimal for vector retrieval.

Query rewriting provides a controlled opportunity to improve the retrieval query while preserving the user's original intent.

The rewrite process is limited to one retry to avoid infinite retrieval loops.

---

# Why No-Answer Routing?

A RAG system should not answer every question.

If the knowledge base does not contain sufficient information, the system should return a controlled no-answer response instead of allowing the LLM to rely on unsupported knowledge.

This helps reduce hallucinations.

---

# Model Caching

Large embedding and reranker models can take significant time and memory to initialize.

The project therefore caches reusable models where appropriate.

For example:

```text
multilingual-e5-small
Cross-Encoder
```

are loaded once and reused instead of repeatedly initializing them.

This improves:

* Startup performance
* Memory usage
* Request latency
* Overall system efficiency

---

# Technologies

* Python
* FastAPI
* LangChain
* LangGraph
* Docling
* ChromaDB
* FastEmbed
* Sentence Transformers
* multilingual-e5-small
* Cross-Encoder Reranking
* LLM Reranking
* EasyOCR
* RapidOCR
* Tesseract OCR
* Pydantic
* Uvicorn
* OpenAI-compatible LLM API

---

# Overall System Architecture

The complete system can be summarized as:

```text
                         DOCUMENT INGESTION
                                │
                                ▼
                             Docling
                                │
                                ├── Text
                                ├── Tables
                                ├── Images
                                └── OCR
                                │
                                ▼
                       Semantic Parent Chunking
                                │
                                ▼
                    Recursive Child Chunking
                                │
                                ▼
                     multilingual-e5-small
                                │
                                ▼
                            ChromaDB
                                │
                                │
                         USER QUERY
                                │
                                ▼
                         Query Embedding
                                │
                                ▼
                         Vector Retrieval
                                │
                                ▼
                          Top 20 Results
                                │
                                ▼
                        Cross-Encoder
                                │
                                ▼
                          Top 10 Results
                                │
                                ▼
                         LLM Reranker
                                │
                         ┌──────┴──────┐
                         │             │
                      Success       Failure
                         │             │
                         ▼             ▼
                    LLM Ranking   Cross-Encoder
                         │          Fallback
                         └──────┬──────┘
                                │
                                ▼
                          Top 5 Results
                                │
                                ▼
                       LLM Relevance Grader
                                │
                     ┌──────────┴──────────┐
                     │                     │
                  Relevant             Not Relevant
                     │                     │
                     ▼                     ▼
                 Generate             Rewrite Query
                     │                     │
                     │                     ▼
                     │                 Retrieval
                     │                     │
                     │                Maximum 1 Retry
                     │                     │
                     ▼                     ▼
                 Final Answer           No Answer
```

---

# Project Goal

The goal of this project is to demonstrate a **robust, modular, explainable, and fault-tolerant RAG architecture** rather than a basic:

```text
Query
  ↓
Vector Search
  ↓
LLM
```

The implemented architecture is:

```text
                    Query
                      │
                      ▼
                 Retrieval
                      │
                      ▼
                Cross-Encoder
                      │
                      ▼
                 LLM Reranker
                      │
                 ┌────┴────┐
                 │         │
              Success    Failure
                 │         │
                 ▼         ▼
            LLM Ranking  Cross-Encoder
                 │        Fallback
                 └────┬────┘
                      │
                      ▼
              Relevance Grader
                      │
              ┌───────┴────────┐
              │                │
           Relevant        Not Relevant
              │                │
              ▼                ▼
          Generate        Rewrite Query
              │                │
              │                ▼
              │            Retrieval
              │                │
              │              Rerank
              │                │
              │              Grade
              │                │
              ▼           Maximum 1 Retry
           Answer              │
                               ▼
                           No Answer
```

The combination of **semantic chunking, multilingual embeddings, vector retrieval, Cross-Encoder reranking, LLM reranking, fallback handling, relevance grading, query rewriting, and controlled routing** provides a stronger foundation for production-oriented RAG applications.

The architecture is designed to make each stage independently testable, observable, and replaceable while maintaining reliable end-to-end behavior.
