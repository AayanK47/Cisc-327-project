from uuid import uuid4

from playwright.sync_api import Page, expect


def test_delete_supplier(page: Page, base_url: str):
    name = f"A4 Supplier {uuid4().hex}"
    page.goto(base_url or "http://127.0.0.1:5000")
    page.get_by_role("link", name="Manage Suppliers").click()
    page.get_by_label("Name", exact=True).fill(name)
    page.get_by_label("Contact Email").fill("orders@example.com")
    page.get_by_role("button", name="Add Supplier").click()

    row = page.get_by_role("row").filter(has=page.get_by_role("cell", name=name, exact=True))
    expect(row).to_be_visible()
    row.get_by_role("button", name="Delete").click()
    expect(row).to_have_count(0)
    page.reload()
    expect(page.get_by_role("heading", name="Suppliers", exact=True)).to_be_visible()
    expect(row).to_have_count(0)


def test_zero_quantity_receipt_is_rejected(page: Page, base_url: str):
    sku = f"A4-{uuid4().hex}"
    page.goto(base_url or "http://127.0.0.1:5000")
    page.get_by_role("link", name="Manage Products").click()
    page.get_by_label("Name", exact=True).fill("Packing tape")
    page.get_by_label("SKU").fill(sku)
    page.get_by_label("Quantity on Hand").fill("5")
    page.get_by_role("button", name="Add Product").click()
    product = page.get_by_role("row").filter(has=page.get_by_role("cell", name=sku, exact=True))
    cells = product.get_by_role("cell")
    expect(cells.nth(4)).to_have_text("5")
    product_id = cells.first.inner_text()

    page.get_by_role("link", name="Transactions", exact=True).click()
    page.get_by_label("Product ID").fill(product_id)
    page.get_by_label("Type").select_option("IN")
    quantity = page.get_by_label("Quantity")
    quantity.fill("0")
    page.get_by_role("button", name="Record").click()
    expect(quantity).to_be_focused()
    assert quantity.evaluate("field => field.validity.rangeUnderflow")

    page.reload()
    product_id_cells = page.locator("tr td:nth-child(2)").and_(
        page.get_by_role("cell", name=product_id, exact=True)
    )
    expect(product_id_cells).to_have_count(0)
    page.get_by_role("link", name="Products", exact=True).click()
    expect(cells.nth(4)).to_have_text("5")
