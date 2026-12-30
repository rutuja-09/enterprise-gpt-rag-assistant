"""Checks that the search index follows changes to documents, and how unanswered questions are recorded."""
from unittest.mock import MagicMock

import pytest

from genAI.ai_workflows.grounded_synthesis import synthesis_engine
from src.audit.audit_model import AuditStatus
from src.documents.document_model import Document
from src.users.user_model import Role


def test_deleting_a_document_removes_it_from_the_index(client, db, make_user, make_document, search_index):
    admin = make_user("admin", Role.ADMIN)
    document = make_document(admin)
    document_id = document.id
    assert client.delete(f"/api/document/{document_id}", headers=admin.headers).status_code == 200
    search_index.get.assert_called_once_with(where={"document_id": document_id})
    search_index.delete.assert_called_once_with(ids=["1_1_0", "1_1_1"])
    assert db.get(Document, document_id) is None


def test_document_is_kept_if_the_index_cannot_be_cleared(client, db, make_user, make_document, search_index):
    admin = make_user("admin", Role.ADMIN)
    document = make_document(admin)
    search_index.delete.side_effect = RuntimeError("index unavailable")
    with pytest.raises(RuntimeError):
        client.delete(f"/api/document/{document.id}", headers=admin.headers)
    assert db.get(Document, document.id) is not None


def test_new_confidentiality_reaches_the_index(client, make_user, make_document, search_index, index_jobs):
    admin = make_user("admin", Role.ADMIN)
    document = make_document(admin)
    response = client.patch(
        f"/api/document/{document.id}", data={"confidentiality": "RESTRICTED"}, headers=admin.headers
    )
    assert response.status_code == 200
    assert response.json()["data"]["status"] == "QUEUED"
    search_index.delete.assert_called_once()
    index_jobs.assert_awaited_once_with(document.id)


def test_document_cannot_be_changed_while_it_is_being_indexed(client, make_user, make_document, search_index, index_jobs):
    admin = make_user("admin", Role.ADMIN)
    document = make_document(admin, status="PROCESSING")
    response = client.patch(f"/api/document/{document.id}", data={"title": "New"}, headers=admin.headers)
    assert response.status_code == 409
    search_index.delete.assert_not_called()


def ask(answer, metadata):
    """Ask one question with a fake index and model; return the saved audit record."""
    engine = object.__new__(synthesis_engine.EnterpriseGroundedEngine)
    engine.vector_db, engine.llm, engine.audit_service = MagicMock(), MagicMock(), MagicMock()
    engine.vector_db.similarity_search_with_score.return_value = [
        (MagicMock(metadata=metadata, page_content="Text"), 0.2)
    ]
    engine.llm.invoke.return_value.answer = answer
    engine.generate_response("How much leave do I get?", "HR", 1, Role.EMPLOYEE)
    return engine.audit_service.create.call_args.args[0]


PUBLIC = {"confidentiality": "PUBLIC", "access_scope": "ALL"}


@pytest.mark.parametrize("answer, metadata, status", [
    ("You get 20 days.", PUBLIC, AuditStatus.SUCCESS),
    ("I couldn't find this information in the indexed documents.", PUBLIC, AuditStatus.NO_ANSWER),
    ("unused", {**PUBLIC, "confidentiality": "RESTRICTED"}, AuditStatus.NO_ANSWER),
])
def test_question_status_is_recorded(answer, metadata, status):
    assert ask(answer, metadata).status == status
