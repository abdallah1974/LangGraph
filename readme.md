# LangGraph RAG System

A production-oriented Retrieval-Augmented Generation (RAG) system built with **LangGraph, LangChain, FastAPI, vector search, semantic chunking, reranking, and LLM-based relevance grading**.

The project demonstrates how to build a modular RAG pipeline where each stage is represented as a node in a LangGraph workflow.

---

## Architecture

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
                    │  Vector Search  │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │    Reranking    │
                    │  Cross Encoder  │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  LLM Relevance  │
                    │     Grader      │
                    └────────┬────────┘
                             │
                  ┌──────────┴──────────┐
                  │                     │
             Relevant               Not Relevant
                  │                     │
                  ▼                     ▼
             ┌─────────┐        ┌───────────────┐
             │ Generate│        │ Rewrite Query │
             └────┬────┘        └───────┬───────┘
                  │                     │
                  │                     ▼
                  │                 Retrieval
                  │                     │
                  │              Maximum 1 retry
                  │                     │
                  ▼                     ▼
              Final Answer          No Answer
```

## Features

- LangGraph-based RAG workflow
- Modular document loader architecture
- Loader factory for different file types
- Semantic document chunking
- Vector similarity retrieval
- Cross-encoder reranking
- LLM-based relevance grading
- Automatic query rewriting
- Controlled retrieval retry
- LLM answer generation
- Source tracking
- FastAPI REST API
- Structured API responses
- Configurable company LLM through environment variables
- Cached embedding and reranker models
- Metadata preservation including file name, page and chunk ID

## RAG Pipeline

The system follows a multi-stage RAG pipeline designed to improve retrieval quality and prevent unsupported answers.

### 1. Document Loading

Documents are loaded through a loader factory.

The architecture allows different document types to use different loaders without changing the rest of the ingestion pipeline.

```
File
 │
 ▼
Loader Factory
 │
 ├── PDF Loader
 ├── Text Loader
 └── Other loaders
```

### 2. Semantic Chunking

Documents are divided into meaningful chunks before being embedded.

The goal is to preserve semantic relationships between pieces of information instead of treating an entire document as a single chunk.

Each chunk preserves metadata such as:

- File name
- Page number
- Chunk ID

### 3. Vector Retrieval

The user's query is converted into an embedding and compared against document embeddings stored in the vector database.

The initial retrieval stage returns the top candidate documents.

Current configuration:

- Top 20 documents

### 4. Reranking

The retrieved documents are passed through a reranker.

The reranker evaluates the relationship between:

`User Query ↔ Retrieved Document`

and assigns a relevance score.

The best documents are then selected for the generation stage.

Current configuration:

```
20 retrieved documents
        ↓
5 reranked documents
```

### 5. LLM Relevance Grading

After reranking, an LLM evaluates whether the retrieved documents actually contain enough information to answer the user's question.

The grader returns a structured result:

```json
{
  "relevant": true,
  "reason": "The retrieved documents contain information about the company's services."
}
```

This provides an additional quality-control layer before answer generation.

### 6. Query Rewriting

If the retrieved context is not relevant, LangGraph can rewrite the user's query and run retrieval again.

Example:

```
Original:
Who won the FIFA World Cup in 1986?

Rewritten:
Who won the 1986 FIFA World Cup?
```

The rewrite step preserves the original intent while attempting to improve retrieval.

The system limits rewriting to prevent infinite retrieval loops.

### 7. Answer Generation

If the retrieved context passes the relevance grader, the LLM generates an answer using only the retrieved documents.

If the context is insufficient, the system returns a controlled no-answer response instead of generating unsupported information.

## LangGraph Workflow

The main LangGraph workflow contains the following nodes:

```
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

Conditional routing determines the next step based on the relevance grading result.

### Routing Logic

```
Relevant
   │
   └──► Generate Answer

Not Relevant + Rewrite Available
   │
   └──► Rewrite Query → Retrieve → Rerank → Grade

Not Relevant + Rewrite Already Used
   │
   └──► No Answer
```

## API

### Health Check

```
GET /health
```

Example response:

```json
{
  "status": "ok"
}
```

### Ask

```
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
      "reranked_count": 5,
      "reranked": [
        {
          "rank": 1,
          "score": -2.9767,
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

The API response exposes the important RAG pipeline information, including:

- Original query
- Search query
- Whether query rewriting occurred
- Rewrite count
- Number of retrieved documents
- Number of reranked documents
- Reranking results
- LLM grading result
- Grading reason
- Final answer
- Source metadata

## Project Structure

```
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
│   │   └── chunking/
│   │       └── ...
│   │
│   ├── retrieval/
│   │   ├── vector_store.py
│   │   └── reranker.py
│   │
│   └── main.py
│
├── data/
│
├── tests/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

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

```bash
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```
COMPANY_API_BASE=your_api_base
COMPANY_API_KEY=your_api_key
COMPANY_MODEL=your_model_name
```

The application uses an OpenAI-compatible API interface for the company LLM.

**Important**

Never commit your `.env` file or API credentials to GitHub.

Use `.env.example` to document the required variables:

```
COMPANY_API_BASE=
COMPANY_API_KEY=
COMPANY_MODEL=
```

## Running the API

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Or:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The API will be available at:

```
http://localhost:8000
```

Swagger UI:

```
http://localhost:8000/docs
```

## Testing

### Using Swagger

Open:

```
http://localhost:8000/docs
```

Select:

```
POST /ask
```

Use:

```json
{
  "query": "What services does the company provide?"
}
```

### Using cURL

```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d "{\"query\":\"What services does the company provide?\"}"
```

## Example RAG Scenarios

### Relevant Question

Question: *What services does the company provide?*

The system retrieves relevant company information, reranks the documents, confirms their relevance using the LLM grader, and generates an answer.

```
Retrieve → Rerank → Grade → Generate
```

### Poor Retrieval

Question: *What is the capital of France?*

If the knowledge base does not contain information about the question:

```
Retrieve → Rerank → Grade
                      │
                      ▼
                  Not Relevant
                      │
                      ▼
                 Rewrite Query
                      │
                      ▼
                   Retrieve
                      │
                      ▼
                  Not Relevant
                      │
                      ▼
                  No Answer
```

The system avoids hallucinating an answer outside the knowledge base.

## Design Decisions

### Why LangGraph?

LangGraph makes the RAG workflow explicit and allows conditional execution.

Instead of a simple linear chain:

```
Query → Retrieval → LLM
```

the system can make decisions:

```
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

This makes the system easier to control and extend.

### Why Vector Retrieval?

Vector retrieval allows the system to find documents based on semantic similarity rather than requiring exact keyword matches.

For example:

Question: *What services does the company offer?*

can retrieve documents containing:

- Corporate Services Portfolio
- Business Travel Management
- MICE Services
- VIP Executive Travel

even though the exact wording may differ.

### Why Reranking?

Vector similarity is useful for retrieving candidate documents, but the initial ranking may not always put the most useful context first.

Reranking provides a second-stage relevance evaluation.

```
Vector Search
     ↓
20 candidates
     ↓
Reranker
     ↓
5 strongest candidates
```

### Why LLM Grading?

The reranker produces numerical relevance scores, but relevance scores alone do not necessarily determine whether the context is sufficient to answer the user's question.

The LLM grader provides a semantic quality check:

```
Retrieved Context
       ↓
   LLM Grader
       ↓
Relevant / Not Relevant
```

### Why Query Rewriting?

Sometimes the user's query is understandable to a human but not optimal for retrieval.

Query rewriting provides a controlled opportunity to improve retrieval without changing the user's original intent.

### Why No-Answer Routing?

A RAG system should not answer every question.

If the knowledge base does not contain enough information, the system should explicitly say so instead of relying on the model's general knowledge.

This helps reduce hallucinations.

## Technologies

- Python
- FastAPI
- LangChain
- LangGraph
- ChromaDB
- FastEmbed
- Sentence Transformers
- Cross-Encoder Reranking
- Pydantic
- Uvicorn
- OpenAI-compatible LLM API


## Project Goal

The goal of this project is to demonstrate a robust and explainable RAG architecture rather than a basic:

```
Query → Vector Search → LLM
```

Instead, the system implements:

```
                    Query
                      │
                      ▼
                 Retrieval
                      │
                      ▼
                  Reranking
                      │
                      ▼
              LLM Relevance Grader
                      │
              ┌───────┴───────┐
              │               │
           Relevant       Not Relevant
              │               │
              ▼               ▼
           Generate        Rewrite Query
              │               │
              │               ▼
              │            Retrieval
              │               │
              │          ┌────┴────┐
              │          │         │
              │       Relevant   Not Relevant
              │          │         │
              ▼          ▼         ▼
             Answer             No Answer
```

This architecture provides better control over retrieval quality, query handling, answer generation, and hallucination prevention.