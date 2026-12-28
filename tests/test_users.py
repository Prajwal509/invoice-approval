USER = {
    "email": "test@email.com",
    "password": "testpassword",
}


def test_create_user_returns_201(client):
    response = client.post("/users", json=USER)

    assert response.status_code == 201
    assert set(response.json()) == {"id","email","created_at"}


def test_repeat_user_email_returns_409(client):
    first = client.post("/users", json=USER)
    second = client.post("/users", json={**USER, "email": USER["email"].upper()})

    assert first.status_code == 201
    assert second.status_code == 409


def test_small_password_returns_422(client):
    response = client.post("/users", json={**USER, "password": "1234567"})

    assert response.status_code == 422


def test_login_returns_token(client):
    client.post("/users", json=USER)

    response = client.post("/login", json=USER)

    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.json()["access_token"]


def test_unknown_email_returns_401(client):
    response = client.post("/login", json=USER) 

    assert response.status_code == 401
    assert response.json()["detail"] == "Wrong email or password"


def test_wrong_password_returns_401(client):
    client.post("/users", json=USER)
   
    response = client.post("/login", json={**USER, "password": "wrongpassword"}) 

    assert response.status_code == 401
    assert response.json()["detail"] == "Wrong email or password"