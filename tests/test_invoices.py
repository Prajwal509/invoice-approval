import pytest
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.schemas.invoice import InvoiceCreate
from app.services.invoices import create_invoice

INVOICE = {
    "vendor": "Acme",
    "invoice_number": "001",
    "invoice_date": "2026-12-01",
    "total_amount": "9000.00",
    "currency": "USD",
}


def test_create_invoice_without_due_date_returns_201(priya):
    response = priya.post("/invoices", json=INVOICE)

    assert response.status_code == 201
    assert response.json()["status"] == "pending"
    assert response.json()["due_date"] is None


def test_negative_amount_returns_422(priya):
    response = priya.post("/invoices", json={**INVOICE, "total_amount": "-5"})

    assert response.status_code == 422


def test_same_number_from_different_vendor_returns_201(priya):
    first = priya.post("/invoices", json=INVOICE)
    second = priya.post("/invoices", json={**INVOICE, "vendor": "Toy Shop"})

    assert first.status_code == 201
    assert second.status_code == 201


def test_save_the_same_bill_twice_returns_409(priya):
    first = priya.post("/invoices", json=INVOICE)
    second = priya.post("/invoices", json=INVOICE)

    assert first.status_code == 201
    assert second.status_code == 409


def test_bill_returns_right_vendor(priya):
    post_response = priya.post("/invoices", json=INVOICE)
    get_response = priya.get(f"/invoices/{post_response.json()["id"]}")

    assert get_response.json()["vendor"] == INVOICE["vendor"]
    assert get_response.status_code == 200


def test_get_notexist_bill_returns_404(priya):
    response = priya.get("/invoices/999")

    assert response.status_code == 404


def test_huge_id_returns_422(priya):
    response = priya.get("/invoices/99999999999")

    assert response.status_code == 422


def test_no_bill_returns_200(priya):
    response = priya.get("/invoices")

    assert response.status_code == 200
    assert response.json() == []


def test_list_skips_newest_and_keeps_order(priya):
    for number in ["001", "002", "003"]:
        priya.post("/invoices", json={**INVOICE, "invoice_number": number})

    response = priya.get("/invoices?limit=2&offset=1")
    numbers = [invoice["invoice_number"] for invoice in response.json()]

    assert response.status_code == 200
    assert numbers == ["002", "001"]


def test_due_date_before_invoice_date_returns_422(priya):
    response = priya.post("/invoices", json={**INVOICE, "due_date": "2026-11-30"})

    assert response.status_code == 422


def test_missing_vendor_returns_422(priya):
    bill = {key: value for key, value in INVOICE.items() if key != "vendor"}

    response = priya.post("/invoices", json=bill)

    assert response.status_code == 422


def test_due_date_on_invoice_date_returns_201(priya):
    response = priya.post("/invoices", json={**INVOICE, "due_date": "2026-12-01"})

    assert response.status_code == 201


def test_create_invoice_without_token_returns_401(client):
    response = client.post("/invoices", json=INVOICE)

    assert response.status_code == 401


def test_list_shows_only_own_bills(priya, rahul):
    priya.post("/invoices", json=INVOICE)

    rahul_list = rahul.get("/invoices").json()
    priya_list = priya.get("/invoices").json()

    assert rahul_list == []
    assert len(priya_list) == 1


def test_other_users_bill_returns_404(priya, rahul):
    priya_post = priya.post("/invoices", json=INVOICE)

    rahul_get = rahul.get(f"/invoices/{priya_post.json()["id"]}")
    priya_get = priya.get(f"/invoices/{priya_post.json()["id"]}")

    assert rahul_get.status_code == 404
    assert priya_get.status_code == 200


def test_unknown_owner_is_not_called_a_duplicate(client,engine):
    with Session(engine) as session:
        with pytest.raises(IntegrityError):
            create_invoice(session, InvoiceCreate(**INVOICE), user_id=999)
