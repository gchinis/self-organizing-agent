import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app("testing")
    app.config["MESSAGE_FILE"] = str(tmp_path / "message.txt")
    with app.test_client() as client:
        yield client


def test_index_returns_200(client):
    response = client.get("/")
    assert response.status_code == 200


def test_index_shows_default_message(client):
    response = client.get("/")
    assert b"Hello, World!" in response.data


def test_login_get(client):
    response = client.get("/login")
    assert response.status_code == 200


def test_login_invalid_credentials(client):
    response = client.post("/login", data={"username": "wrong", "password": "wrong"})
    assert b"Invalid credentials" in response.data


def test_login_valid_redirects_to_admin(client):
    response = client.post(
        "/login",
        data={"username": "admin", "password": "changeme"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Update Message" in response.data


def test_admin_requires_login(client):
    response = client.get("/admin")
    assert response.status_code == 302
    assert "/login" in response.headers["Location"]


def test_admin_update_message(client):
    client.post("/login", data={"username": "admin", "password": "changeme"})
    response = client.post(
        "/admin",
        data={"message": "New message"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    response = client.get("/")
    assert b"New message" in response.data


def test_logout_redirects_home(client):
    client.post("/login", data={"username": "admin", "password": "changeme"})
    response = client.get("/logout", follow_redirects=True)
    assert response.status_code == 200


def test_admin_inaccessible_after_logout(client):
    client.post("/login", data={"username": "admin", "password": "changeme"})
    client.get("/logout")
    response = client.get("/admin")
    assert response.status_code == 302
    assert "/login" in response.headers["Location"]
