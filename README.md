# 🚀 Infosys AI Knowledge Assistant – Enterprise GPT

An enterprise-grade AI-powered knowledge management platform that enables organizations to securely search, retrieve, and interact with internal knowledge using **Generative AI, Retrieval-Augmented Generation (RAG) and Google Gemini**.

The system converts enterprise documents such as:

- HR Policies
- SOPs
- Engineering Documents
- Project Manuals
- Technical Guides
- Business Documents

into an intelligent searchable knowledge base.

Employees can ask questions in natural language and receive **context-aware, citation-backed AI responses** while maintaining enterprise security through **authentication and role-based access control (RBAC).**

---

# 👩‍💻 About This Copy

This is my copy of a team project. The original repository is [nitin28061999/infosys-enterprise-gpt](https://github.com/nitin28061999/infosys-enterprise-gpt).

My work on the team project includes queueing each uploaded document for indexing, marking failed uploads and changing which documents reach the model.

This copy also adds access control and search index fixes, covered by `backend/tests`.

---

# 📌 Project Overview

Traditional enterprise knowledge systems suffer from:

- Information scattered across multiple platforms
- Difficulty finding relevant documents
- Manual searching through large files
- Lack of intelligent assistance

The Infosys AI Knowledge Assistant solves this problem by combining:

- Large Language Models (LLMs)
- Vector Search
- Document Intelligence
- Secure Enterprise Access Control

to provide an AI-powered organizational assistant.

---

# ✨ Key Features

## 🤖 AI Knowledge Assistant

- Natural language conversations
- Context-aware responses
- Retrieval-Augmented Generation (RAG)
- Citation-based answers
- Source document references
- Reduced AI hallucination

---

## 📚 Knowledge Management

Users can upload and manage:

- PDF files
- DOCX documents
- TXT files

Only PDF files can be indexed and searched at the moment. DOCX and TXT files are stored, but indexing them fails.

Features:

- Automatic document processing
- Metadata extraction
- Document categorization
- Knowledge indexing

---

## 🔎 Intelligent Search

The platform provides:

- Semantic document search
- Vector similarity retrieval
- Relevant context extraction
- AI-generated summaries

---

## 🔐 Enterprise Security

Implemented security features:

- JWT authentication
- Role-Based Access Control (RBAC)
- Department-level permissions
- Secure API communication
- Audit logging

Supported roles:

| Role | Permission |
|---|---|
| Administrator | Full system management |
| Knowledge Owner | Manage documents |
| Employee | Search and query knowledge |

---

## 📊 Analytics Dashboard

Provides insights into:

- User activity
- Query history
- Document usage
- Retrieval performance
- Feedback analysis

---

# 🏗️ System Architecture

```
                 User
                  |
                  |
            Next.js Frontend
                  |
                  |
             FastAPI Backend
                  |
        ----------------------
        |                    |
 Authentication          AI Engine
        |                    |
        |              RAG Pipeline
        |                    |
        |        --------------------
        |        |                  |
   PostgreSQL  ChromaDB        Gemini LLM
        |
     Supabase
```

---

# 🛠️ Technology Stack

## Frontend

- Next.js
- React
- TypeScript
- Tailwind CSS
- ShadCN UI

---

## Backend

- FastAPI
- Python
- SQLAlchemy
- JWT Authentication

---

## Artificial Intelligence

- Google Gemini
- LangChain
- Retrieval-Augmented Generation (RAG)

---

## Database

- Supabase PostgreSQL

---

## Vector Database

- ChromaDB

---

## Document Processing

- PyMuPDF

---

## Background Jobs

- Redis
- ARQ

---

## Deployment

- Vercel (Frontend)
- Render (Backend)
- Supabase (Database)

---

# 📂 Project Structure

```
enterprise-gpt-rag-assistant/
│
├── frontend/              Next.js website
│   ├── app/               Pages
│   ├── component/         Interface components
│   └── lib/               API client and login state
│
├── backend/               FastAPI service
│   ├── main.py            Starts the API
│   ├── config/            Settings, database, job queue
│   ├── src/               Auth, users, documents, search, feedback, analytics
│   ├── services/          Upload and indexing jobs
│   ├── genAI/             RAG pipeline, prompts and sample documents
│   ├── utils/             Roles, permissions, tokens
│   ├── tests/             Backend tests
│   └── Readme.md          Full API guide
│
└── ai_workflows/, ingestion_pipeline/, data/, vector_db/, app.py
                           Earlier Streamlit prototype
```

---

# ⚡ Installation Guide

## Clone Repository

```bash
git clone https://github.com/rutuja-09/enterprise-gpt-rag-assistant.git

cd enterprise-gpt-rag-assistant
```

---

# Frontend Setup

Navigate to frontend:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create environment file:

```
frontend/.env.local
```

Add:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Run:

```bash
npm run dev
```

Frontend runs at:

```
http://localhost:3000
```

---

# Backend Setup

Navigate:

```bash
cd backend
```

Create virtual environment:

```bash
python -m venv venv
```

Activate:

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

Install packages:

```bash
pip install -r requirements.txt
```

Copy `backend/.env.example` to `backend/.env` and fill in your own values:

```env
DATABASE_URL=your_postgresql_url

SECRET_KEY=a_long_random_value
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
SUPABASE_BUCKET=documents

REDIS_HOST=redis
REDIS_LOCAL_HOST=localhost
REDIS_PORT=6379

GEMINI_API_KEY=your_gemini_key
```

Create the database tables (first run only):

```bash
python -c "import model.main_model; from config.db_config import createTable; createTable()"
```

Run the API:

```bash
uvicorn main:app --reload
```

Start Redis, then run the indexing worker in a second terminal. Uploaded documents stay queued until it runs:

```bash
arq config.arq_config.WorkerSettings
```

### Create the first admin

Public sign-up always creates an employee. Sign up once, then change that account's role in the database:

```sql
UPDATE users SET role = 'ADMIN' WHERE email = 'you@example.com';
```

An admin can then create other admins and knowledge owners through the API.

Backend:

```
http://localhost:8000
```

API Documentation:

```
http://localhost:8000/docs
```

---

# 🔄 RAG Workflow

```
Document Upload
       |
       |
Document Processing
       |
       |
Text Extraction
       |
       |
Embedding Generation
       |
       |
Vector Storage
       |
       |
User Query
       |
       |
Semantic Retrieval
       |
       |
Gemini Response Generation
       |
       |
Citation-backed Answer
```

---

# 🔌 MCP Integrations

Future supported connectors:

- File System
- SharePoint
- Jira
- GitHub
- Confluence

---

# 🧪 Testing

From the `backend` folder, with its packages installed:

```bash
pip install pytest httpx
python -m pytest tests
```

The tests cover account roles, document permissions, search index updates and how unanswered questions are recorded. They use a temporary database and need no API keys. There are no frontend tests yet, and the quality of the AI answers is not tested.

---

# 🚀 Deployment

## Frontend

Platform:

```
Vercel
```

---

## Backend

Platform:

```
Render
```

---

## Database

Platform:

```
Supabase PostgreSQL
```

---

# 🔒 Security Guidelines

Never commit:

```
.env
.env.local
node_modules/
venv/
*.key
*.pem
```

Use:

- Environment variables
- Secret management
- API key rotation

---

# 📈 Future Enhancements

Planned improvements:

- SharePoint integration
- Jira integration
- Confluence integration
- Hybrid search
- OCR document processing
- Voice assistant
- Multi-language support
- Streaming AI responses

---

# 👥 Team Contribution

## Frontend Team

Responsible for:

- User Interface
- Dashboard
- Authentication pages
- Chat interface
- Admin interface
- Responsive design


## Backend Team

Responsible for:

- APIs
- Authentication
- Database
- Document services


## AI/ML Team

Responsible for:

- RAG pipeline
- Embeddings
- Gemini integration
- Retrieval optimization


## DevOps Team

Responsible for:

- Deployment
- CI/CD
- Documentation
- Security

---

# 📄 License

This project is developed as part of the **Infosys Enterprise GPT Capstone/Hackathon Project** for educational and demonstration purposes.

---

# ⭐ Acknowledgement

Built using modern AI technologies to demonstrate how enterprise organizations can transform internal knowledge management using Generative AI.
