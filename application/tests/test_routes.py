import pytest

from app import create_app


@pytest.fixture
def app(tmp_path):
    return create_app({
        "TESTING": True,
        "MESSAGE_FILE": str(tmp_path / "message.json"),
        "ADMIN_PASSWORD": "testpass",
    })


@pytest.fixture
def client(app):
    with app.test_client() as c:
        yield c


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
        "MESSAGE_FILE": str(tmp_path / "message.json"),
        "ADMIN_PASSWORD": "testpass",
    }
    app1 = create_app(config)
    with app1.test_client() as c:
        c.post("/admin", data={"password": "testpass", "message": "Persisted"})

    app2 = create_app(config)
    with app2.test_client() as c:
        assert c.get("/").data == b"Persisted"
