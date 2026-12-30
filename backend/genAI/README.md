# AI Pipeline

This folder reads uploaded documents and answers questions about them. The [backend](../Readme.md) uses it, so you do not start it separately.

## Adding a document

1. The background worker passes an uploaded PDF to `ingestion_pipeline/embedding_jobs/vector_indexer.py`.
2. The text is split into pieces of up to 1,000 characters, with an overlap of 200.
3. Each piece is saved in ChromaDB (`vector_db/`) with its document, page, department, owner and access settings.

Only PDF files can be read.

## Answering a question

1. `ai_workflows/grounded_synthesis/synthesis_engine.py` finds the 20 closest pieces of text.
2. Pieces the user is not allowed to see are removed. The check uses the role, department and access settings.
3. Gemini receives the question and the remaining text. It is told to use only that text, name its sources, and say when the answer is not there.
4. The backend returns the answer with its sources, a confidence score and a suggested next step.

These instructions guide the model but cannot guarantee a correct answer. The confidence score also comes from the model, so check the sources.

## Settings

| Setting | Value |
|---|---|
| Answer model | `gemini-3.5-flash-lite` |
| Embedding model, which turns text into numbers for search | `gemini-embedding-2-preview` |
| API key | `GEMINI_API_KEY` in the backend's environment file |

## Leftovers from the prototype

`app.py`, `ai_workflows/rag_retrieval/` and the job title list in `ai_workflows/query_classification/` come from the [earlier prototype](../../ai_workflows/README.md). `app.py` does not work with the current pipeline. The job title list no longer affects answers, but the pipeline still imports the file, so do not delete it. The PDFs in `data/` are samples and are not indexed automatically.
