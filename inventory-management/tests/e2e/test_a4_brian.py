"""Brian's Assignment 4 Playwright end-to-end tests.

The Flask application must already be running. By default the tests target
http://127.0.0.1:5000; set BASE_URL to test another host.
"""

import os
from uuid import uuid4

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:5000").rstrip("/")


def _create_product(page, quantity_on_hand):
    """Create a uniquely named product through the real web interface."""
    token = uuid4().hex[:8].upper()
    product_name = f"A4 E2E Product {token}"
    sku = f"A4-{token}"

    page.goto(f"{BASE_URL}/ui/products")
    page.get_by_label("Name").fill(product_name)
    page.get_by_label("SKU").fill(sku)
    page.get_by_label("Unit Price").fill("4.50")
    page.get_by_label("Quantity on Hand").fill(str(quantity_on_hand))
    page.get_by_role("button", name="Add Product").click()

    product_row = page.locator("table tr").filter(has_text=sku)
    assert product_row.count() == 1, "The new product should appear in the products table."
    product_id = int(product_row.locator("td").nth(0).inner_text())
    return product_id, sku


def _find_transaction_row(page, product_id, transaction_type, quantity):
    """Return whether the transaction table contains the expected row."""
    rows = page.locator("table tr")
    for index in range(1, rows.count()):
        cells = rows.nth(index).locator("td").all_inner_texts()
        if (
            len(cells) >= 5
            and cells[1].strip() == str(product_id)
            and cells[3].strip() == transaction_type
            and cells[4].strip() == str(quantity)
        ):
            return True
    return False


def test_outgoing_stock_transaction_updates_inventory(page):
    """Successful workflow: record an OUT transaction and verify stock falls."""
    product_id, sku = _create_product(page, quantity_on_hand=10)

    page.goto(f"{BASE_URL}/ui/transactions")
    page.get_by_label("Product ID").fill(str(product_id))
    page.get_by_label("Type").select_option("OUT")
    page.get_by_label("Quantity").fill("3")
    page.get_by_role("button", name="Record").click()

    assert _find_transaction_row(page, product_id, "OUT", 3), (
        "The outgoing stock transaction should appear in the transactions table."
    )

    page.goto(f"{BASE_URL}/ui/products")
    product_row = page.locator("table tr").filter(has_text=sku)
    assert product_row.count() == 1
    assert product_row.locator("td").nth(4).inner_text().strip() == "7", (
        "Recording an OUT transaction for 3 units should reduce stock from 10 to 7."
    )


def test_zero_quantity_transaction_is_blocked_by_form_validation(page):
    """Boundary case: the browser must reject a transaction with quantity zero."""
    product_id, sku = _create_product(page, quantity_on_hand=5)

    page.goto(f"{BASE_URL}/ui/transactions")
    page.get_by_label("Product ID").fill(str(product_id))
    page.get_by_label("Type").select_option("OUT")
    quantity_input = page.get_by_label("Quantity")
    quantity_input.fill("0")

    transaction_rows_before = page.locator("table tr").count()
    page.get_by_role("button", name="Record").click()

    # The existing HTML form declares min="1". Chromium's native constraint
    # validation should prevent the POST from being submitted.
    assert quantity_input.evaluate("element => element.validity.valid") is False
    assert quantity_input.evaluate("element => element.validationMessage")
    assert page.url.endswith("/ui/transactions")
    assert page.locator("table tr").count() == transaction_rows_before, (
        "A zero-quantity transaction must not be added to the transaction table."
    )
    assert not _find_transaction_row(page, product_id, "OUT", 0)

    page.goto(f"{BASE_URL}/ui/products")
    product_row = page.locator("table tr").filter(has_text=sku)
    assert product_row.count() == 1
    assert product_row.locator("td").nth(4).inner_text().strip() == "5", (
        "A rejected zero-quantity transaction must leave stock unchanged."
    )
