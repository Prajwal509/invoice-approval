INVOICE = {
    "vendor": "Acme",
    "invoice_number": "001",
    "invoice_date": "2026-12-01",
    "total_amount": "9000.00",
    "currency": "USD",
}


def test_create_invoice_without_due_date_returns_201(client):
    response = client.post("/invoices", json=INVOICE)

    assert response.status_code == 201
    assert response.json()["status"] == "pending"
    assert response.json()["due_date"] is None


def test_negative_amount_returns_422(client):
    response = client.post("/invoices", json={**INVOICE, "total_amount": "-5"})

    assert response.status_code == 422


def test_same_number_from_different_vendor_returns_201(client):
    first = client.post("/invoices", json=INVOICE)
    second = client.post("/invoices", json={**INVOICE, "vendor": "Toy Shop"})

    assert first.status_code == 201
    assert second.status_code == 201


def test_save_the_same_bill_twice_returns_409(client):
    first = client.post("/invoices", json=INVOICE)
    second = client.post("/invoices", json=INVOICE)

    assert first.status_code == 201
    assert second.status_code == 409


def test_bill_returns_right_vendor(client):
    post_response = client.post("/invoices", json=INVOICE)
    get_response = client.get(f"/invoices/{post_response.json()["id"]}")

    assert get_response.json()["vendor"] == INVOICE["vendor"]
    assert get_response.status_code == 200


def test_get_notexist_bill_returns_404(client):
    response = client.get("/invoices/999")

    assert response.status_code == 404


def test_huge_id_returns_422(client):
    response = client.get("/invoices/99999999999")

    assert response.status_code == 422