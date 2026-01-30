from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_login():
    # Create user first
    user_data = {"username": "testuser", "email": "test@example.com", "password": "password"}
    client.post("/users", json=user_data)
    
    response = client.post("/login", json={"email": "test@example.com", "password": "password"})
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_wrong_password():
    response = client.post(
        "/login",
        json={
            "email": "test@example.com",
            "password": "wrong password"
        }
    )

    assert response.status_code == 404

def test_login_missing_password():
    response = client.post(
        "/login",
        json={
            "username": "admin"
        }
    )

    assert response.status_code == 422