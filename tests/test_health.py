from sqlalchemy.exc import OperationalError

from app.database import get_db
from app.main import app


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_ready_when_db_is_up(client):
    assert client.get("/ready").status_code == 200


def test_ready_is_503_when_db_is_down(client):
    class BrokenSession:
        def execute(self, *args, **kwargs):
            raise OperationalError("SELECT 1", {}, Exception("connection refused"))

    app.dependency_overrides[get_db] = lambda: BrokenSession()

    response = client.get("/ready")

    assert response.status_code == 503
    assert response.json() == {"status": "unavailable"}


def test_unknown_url_uses_our_error_format(client):
    response = client.get("/nope", headers={"X-Request-ID": "abc-123"})

    assert response.status_code == 404
    assert response.json()["error"]["code"] == "not_found"
    assert response.json()["error"]["request_id"] == "abc-123"
    assert response.headers["X-Request-ID"] == "abc-123"


def test_bad_request_id_is_replaced(client):
    response = client.get("/health", headers={"X-Request-ID": "bad id with spaces"})

    assert response.headers["X-Request-ID"] != "bad id with spaces"
    assert len(response.headers["X-Request-ID"]) == 32  # a fresh uuid4 hex
