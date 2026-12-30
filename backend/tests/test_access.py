"""Checks who can create accounts, sign in, and read or change data."""
import pytest

from src.documents.document_model import Document
from src.users.user_model import Department, Role, User

NEW_USER = {"name": "New User", "email": "new@example.com", "department": "HR", "password": "blue-kettle-42"}
PRIVILEGED_SIGNUPS = ["/api/auth/signup/admin", "/api/auth/signup/knowledgeOwner"]


@pytest.mark.parametrize("path", PRIVILEGED_SIGNUPS)
def test_only_an_admin_can_create_privileged_accounts(client, db, make_user, path):
    assert client.post(path, json=NEW_USER).status_code == 401
    assert client.post(path, json=NEW_USER, headers=make_user("employee").headers).status_code == 403
    assert db.query(User).filter(User.email == NEW_USER["email"]).count() == 0
    assert client.post(path, json=NEW_USER, headers=make_user("admin", Role.ADMIN).headers).status_code == 201


def test_public_signup_creates_an_employee(client, db):
    assert client.post("/api/auth/signup", json=NEW_USER).status_code == 201
    assert db.query(User).one().role == Role.EMPLOYEE


def test_deleted_user_cannot_sign_in(client, make_user):
    make_user("active")
    make_user("removed", is_deleted=True)
    form = {"password": "blue-kettle-42"}
    assert client.post("/api/auth/signin", data={"username": "active@example.com", **form}).status_code == 200
    assert client.post("/api/auth/signin", data={"username": "removed@example.com", **form}).status_code == 401


def test_employee_can_only_read_their_own_details(client, make_user):
    first, second, admin = make_user("first"), make_user("second"), make_user("admin", Role.ADMIN)
    assert client.get(f"/api/user/{first.id}", headers=first.headers).status_code == 200
    assert client.get(f"/api/user/{second.id}", headers=first.headers).status_code == 403
    assert client.get(f"/api/user/{second.id}", headers=admin.headers).status_code == 200


def test_only_an_admin_can_read_the_whole_index(client, make_user, search_index):
    owner = make_user("owner", Role.KNOWLEDGE_OWNER)
    assert client.get("/api/document/vector-db", headers=owner.headers).status_code == 403
    assert client.get("/api/document/vector-db", headers=make_user("admin", Role.ADMIN).headers).status_code == 200


def test_knowledge_owner_cannot_change_another_department(client, db, make_user, make_document, search_index, index_jobs):
    hr = make_user("hr", Role.KNOWLEDGE_OWNER)
    sales = make_user("sales", Role.KNOWLEDGE_OWNER, Department.SALES)
    document = make_document(hr)
    change = {"title": "Changed"}
    assert client.patch(f"/api/document/{document.id}", data=change, headers=sales.headers).status_code == 403
    assert client.post(f"/api/document/indexing/{document.id}", headers=sales.headers).status_code == 403
    assert db.get(Document, document.id).title == "Leave policy"
    index_jobs.assert_not_called()
    assert client.patch(f"/api/document/{document.id}", data=change, headers=hr.headers).status_code == 200
    assert db.get(Document, document.id).title == "Changed"
