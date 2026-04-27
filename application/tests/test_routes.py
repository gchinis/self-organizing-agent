import pytest

from app import create_app
from app.message import DEFAULT_MESSAGE, MessageService


# --- stub ------------------------------------------------------------------

class InMemoryRepository:
    def __init__(self, initial=None):
        self._value = initial

    def get(self):
        return self._value

    def set(self, message):
        self._value = message


# --- fixtures ---------------------------------------------------------------

@pytest.fixture
def app(tmp_path):
    return create_app({
        "TESTING": True,
        "DATABASE": str(tmp_path / "test.db"),
        "ADMIN_PASSWORD": "testpass",
    })


@pytest.fixture
def client(app):
    with app.test_client() as c:
        yield c


@pytest.fixture
def stub_app():
    """App with an in-memory service — no DB required."""
    a = create_app({"TESTING": True, "ADMIN_PASSWORD": "testpass"})
    a.message_service = MessageService(InMemoryRepository())
    return a


@pytest.fixture
def stub_client(stub_app):
    with stub_app.test_client() as c:
        yield c


# --- integration tests (real SQLite) ----------------------------------------

def test_homepage_default(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.data == b"Hello world!"


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_admin_get_shows_current_message(client):
    response = client.get("/admin")
    assert response.status_code == 200
    assert b"Hello world!" in response.data


def test_admin_wrong_password_rejected(client):
    response = client.post("/admin", data={"password": "wrong", "message": "Hacked"})
    assert response.status_code == 200
    assert b"Invalid password" in response.data


def test_admin_wrong_password_does_not_update(client):
    client.post("/admin", data={"password": "wrong", "message": "Hacked"})
    assert client.get("/").data == b"Hello world!"


def test_admin_update_message(client):
    response = client.post("/admin", data={"password": "testpass", "message": "New message"})
    assert response.status_code == 200
    assert b"Message updated" in response.data


def test_homepage_reflects_updated_message(client):
    client.post("/admin", data={"password": "testpass", "message": "New message"})
    assert client.get("/").data == b"New message"


def test_message_persists_across_restarts(tmp_path):
    config = {
        "TESTING": True,
        "DATABASE": str(tmp_path / "test.db"),
        "ADMIN_PASSWORD": "testpass",
    }
    app1 = create_app(config)
    with app1.test_client() as c:
        c.post("/admin", data={"password": "testpass", "message": "Persisted"})

    app2 = create_app(config)
    with app2.test_client() as c:
        assert c.get("/").data == b"Persisted"


# --- route unit tests (stub service) ----------------------------------------

def test_stub_homepage_default(stub_client):
    assert stub_client.get("/").data == DEFAULT_MESSAGE.encode()


def test_stub_admin_update_and_reflect(stub_client):
    stub_client.post("/admin", data={"password": "testpass", "message": "Stub msg"})
    assert stub_client.get("/").data == b"Stub msg"


def test_stub_wrong_password_no_update(stub_client):
    stub_client.post("/admin", data={"password": "bad", "message": "Nope"})
    assert stub_client.get("/").data == DEFAULT_MESSAGE.encode()


# --- service unit tests -----------------------------------------------------

def test_service_returns_default_when_empty():
    svc = MessageService(InMemoryRepository())
    assert svc.get_message() == DEFAULT_MESSAGE


def test_service_stores_and_retrieves():
    svc = MessageService(InMemoryRepository())
    svc.set_message("hello")
    assert svc.get_message() == "hello"
