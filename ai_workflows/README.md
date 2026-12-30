# Earlier Prototype

This folder belongs to the first version of Enterprise GPT, a small Streamlit app. The current app uses the [FastAPI backend](../backend/Readme.md) and the [Next.js website](../frontend/README.md) instead. The prototype is kept for reference.

## How it was designed

1. The user picks a job title in the sidebar.
2. `query_classification/rbac_classifier.py` looks up which departments that job title may see.
3. `grounded_synthesis/synthesis_engine.py` finds the 5 closest pieces of text from those departments in ChromaDB.
4. Gemini 2.5 Flash answers using only that text.
5. The app shows the answer with its sources.

There is no login: anyone can pick any job title. It demonstrates the idea and does not protect documents.

## Files

| Path from the main folder | Purpose |
|---|---|
| `app.py` | Streamlit page |
| `ai_workflows/query_classification/` | Departments allowed for each job title |
| `ai_workflows/grounded_synthesis/` | Search and answer |
| `ai_workflows/citation_builder/` | Answer format and sources |
| `ai_workflows/rag_retrieval/` | Command-line search test |
| `ai_workflows/requirments.py` | List of packages |
| `ingestion_pipeline/` | Reads the PDFs in `data/` and saves them in `vector_db/` |

## Known problem

The indexing script and the app no longer match. The script saves to `vector_db/`, while the app reads a collection called `documents` from `backend/chroma_db/`. The app will therefore not find newly indexed PDFs without a code change.
