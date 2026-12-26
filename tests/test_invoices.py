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


def test_no_bill_returns_200(client):
    response = client.get("/invoices")

    assert response.status_code == 200
    assert response.json() == []


def test_list_skips_newest_and_keeps_order(client):
    for number in ["001", "002", "003"]:
        client.post("/invoices", json={**INVOICE, "invoice_number": number})

    response = client.get("/invoices?limit=2&offset=1")
    numbers = [invoice["invoice_number"] for invoice in response.json()]

    assert response.status_code == 200
    assert numbers == ["002", "001"]


def test_due_date_before_invoice_date_returns_422(client):
    response = client.post("/invoices", json={**INVOICE, "due_date": "2026-11-30"})

    assert response.status_code == 422


def test_missing_vendor_returns_422(client):
    bill = {key: value for key, value in INVOICE.items() if key != "vendor"}

    response = client.post("/invoices", json=bill)

    assert response.status_code == 422


def test_due_date_on_invoice_date_returns_201(client):
    response = client.post("/invoices", json={**INVOICE, "due_date": "2026-12-01"})

    assert response.status_code == 201