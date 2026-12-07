"""Tests for the sales page and the CSV export of sales (story S3)."""
import csv
import io

from app import db
from app.models.product import Product


def test_sales_csv_export_has_header_and_one_row_per_sale(client):
    p = Product(name="Coffee Cup Sleeve", price=6, stock=70, reorder_level=5)
    db.session.add(p)
    db.session.commit()
    client.post("/sales/record", data={"product_id": str(p.id), "quantity": "3", "note": "Cash"})
    client.post("/sales/record", data={"product_id": str(p.id), "quantity": "1"})

    response = client.get("/sales/export/csv")
    assert response.status_code == 200
    assert response.mimetype == "text/csv"
    assert "attachment" in response.headers["Content-Disposition"]

    rows = list(csv.reader(io.StringIO(response.get_data(as_text=True))))
    assert rows[0] == ["Sale ID", "Date", "Note", "Total (SAR)"]
    assert len(rows) == 3
    totals = sorted(float(r[3]) for r in rows[1:])
    assert totals == [6.0, 18.0]


def test_invalid_sale_form_shows_message_and_saves_nothing(client):
    p = Product(name="Greeting Card", price=5, stock=2, reorder_level=1)
    db.session.add(p)
    db.session.commit()
    response = client.post("/sales/record", data={"product_id": str(p.id), "quantity": "5"},
                           follow_redirects=True)
    assert b"Not enough stock" in response.data
    assert db.session.get(Product, p.id).stock == 2


def test_sales_page_shows_prices_in_sar(client):
    db.session.add(Product(name="Keychain Koozie", price=10, stock=34, reorder_level=5))
    db.session.commit()
    assert b"SAR" in client.get("/sales/").data
