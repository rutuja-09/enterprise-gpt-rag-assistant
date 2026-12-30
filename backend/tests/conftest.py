"""Test setup: a temporary SQLite database, fake settings and fake outside services.

No API keys, network, Redis, Supabase or Gemini are needed.
Run from the backend folder: python -m pytest tests
"""
import os
import sys
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

os.environ.update({
    "DATABASE_URL": "sqlite://",
    "SECRET_KEY": "only-for-tests-0123456789-0123456789",
    "ALGORITHM": "HS256",
    "ACCESS_TOKEN_EXPIRE_MINUTES": "5",
    "SUPABASE_URL": "http://supabase.invalid",
    "SUPABASE_KEY": "unused",
    "SUPABASE_BUCKET": "documents",
    "REDIS_HOST": "localhost",
    "REDIS_LOCAL_HOST": "localhost",
    "REDIS_PORT": "6379",
    "GEMINI_API_KEY": "unused",
})

# Replace the packages that would contact outside services.
for name in (
    "supabase", "arq", "arq.connections", "chromadb", "pypdf", "google.genai",
    "langchain_chroma", "langchain_google_genai", "langchain_core",
    "langchain_core.documents", "langchain_text_splitters",
    "langchain_community", "langchain_community.document_loaders",
):
    sys.modules[name] = MagicMock()

import sqlalchemy
from fastapi.testclient import TestClient
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from config.db_config import Base, get_db
from main import app
from src.documents import document_service
from src.documents.document_model import Document
from src.users.user_model import Department, Role, User
from utils.jwt_util import create_access_token
from utils.password_util import hashPassword


@pytest.fixture
def db():
    engine = sqlalchemy.create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine, tables=[User.__table__, Document.__table__])
    session = sessionmaker(bind=engine)()
    yield session
    session.close()


@pytest.fixture
def client(db):
    app.dependency_overrides[get_db] = lambda: db
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def make_user(db):
    def make(name, role=Role.EMPLOYEE, department=Department.HR, is_deleted=False):
        user = User(
            name=name, email=f"{name}@example.com", password=hashPassword("blue-kettle-42"),
            role=role, department=department, is_deleted=is_deleted,
        )
        db.add(user)
        db.commit()
        token = create_access_token(
            {"id": user.id, "role": user.role, "department": user.department}
        )
        user.headers = {"Authorization": f"Bearer {token}"}
        return user
    return make


@pytest.fixture
def make_document(db):
    def make(owner, department="HR", status="COMPLETED"):
        document = Document(
            title="Leave policy", department=department, owner_id=owner.id,
            file_path="documents/x.pdf", status=status, document_type="HR_POLICY",
            confidentiality="INTERNAL", access_scope="ALL",
        )
        db.add(document)
        db.commit()
        return document
    return make


@pytest.fixture
def search_index(monkeypatch):
    """Stand-in for the Chroma index, holding two chunks for any document."""
    index = MagicMock()
    index.get.return_value = {"ids": ["1_1_0", "1_1_1"]}
    monkeypatch.setattr(document_service, "Chroma", MagicMock(return_value=index))
    return index


@pytest.fixture
def index_jobs(monkeypatch):
    jobs = AsyncMock()
    monkeypatch.setattr(document_service.ArqService, "enqueue_index_job", jobs)
    return jobs
