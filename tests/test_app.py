
import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app({
        "TESTING": True,
        "DATABASE": str(tmp_path / "test.sqlite")
    })

    with app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"TaskFlow" in response.data


def test_add_task(client):
    response = client.post(
        "/add",
        data={"title": "Complete DevOps Assignment"},
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Complete DevOps Assignment" in response.data


def test_complete_task(client):
    client.post("/add", data={"title": "Test Task"})

    with client.application.app_context():
        db = client.application.get_db()
        task_id = db.execute(
            "SELECT id FROM tasks"
        ).fetchone()["id"]

    response = client.post(
        f"/complete/{task_id}",
        follow_redirects=True
    )

    assert response.status_code == 200

    with client.application.app_context():
        db = client.application.get_db()
        task = db.execute(
            "SELECT completed FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

    assert task["completed"] == 1


def test_delete_task(client):
    client.post("/add", data={"title": "Delete Me"})

    response = client.post(
        "/delete/1",
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Delete Me" not in response.data


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"
    assert response.json["database"] == "connected"


def test_metrics_endpoint(client):
    response = client.get("/metrics")

    assert response.status_code == 200
    assert b"taskflow_tasks_created_total" in response.data
