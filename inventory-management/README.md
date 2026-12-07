# Inventory Management System (IMS)

A small Flask REST API for tracking products, suppliers, and stock transactions.
Data is stored **in memory** (plain Python objects, no database) and is reset
every time the app restarts — this project is meant to run before you've
covered databases.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

The API runs at `http://127.0.0.1:5000`.

## Web UI

Open `http://127.0.0.1:5000/` in a browser for a basic HTML front end (plain
forms and tables, no JavaScript) to add/delete products and suppliers, and
record stock transactions:

| Page | Path |
|---|---|
| Home | `/` |
| Products | `/ui/products` |
| Suppliers | `/ui/suppliers` |
| Transactions | `/ui/transactions` |

This UI is separate from the JSON API below — it's there so you can see the
app working without a REST client, and calls the same in-memory store.

## Entities

- **Product**: `id, name, sku, unit_price, quantity_on_hand, reorder_level, category, unit_of_measure, locations`
- **Supplier**: `id, name, contact_email`
- **Transaction**: `id, product_id, supplier_id, type (IN/OUT), quantity, transaction_date`
- **PurchaseOrder**: `id, supplier_id, product_id, quantity_ordered, status, created_date, received_date, received_quantity, discrepancy_note`

## JSON API Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/products` | List/search products (optional `?name=`, `?sku=`, `?category=`, `?supplier=`) |
| POST | `/products` | Create a product (supports `category`, `unit_of_measure`, up to 3 `locations`) |
| GET | `/products/low-stock` | List products at or below their `reorder_level` |
| GET | `/products/<id>` | Get one product |
| PUT | `/products/<id>` | Update a product |
| DELETE | `/products/<id>` | Delete a product |
| GET | `/products/<id>/stock-level` | Current quantity on hand |
| POST | `/products/<id>/reconcile` | Reconcile stock with `physical_count` and mandatory `reason` |
| GET | `/products/reconciliations` | List all inventory reconciliation adjustment records |
| GET | `/suppliers` | List all suppliers |
| POST | `/suppliers` | Create a supplier |
| GET | `/suppliers/<id>` | Get one supplier |
| PUT | `/suppliers/<id>` | Update a supplier |
| DELETE | `/suppliers/<id>` | Delete a supplier |
| GET | `/suppliers/<id>/products` | List products received from a supplier |
| POST | `/transactions` | Record a stock movement (`product_id`, `type`: IN/OUT, `quantity`, optional `supplier_id`, `confirm`) |
| GET | `/transactions?product_id=&supplier_id=` | Look up transactions by product or supplier |
| GET | `/purchase-orders` | List all purchase orders |
| POST | `/purchase-orders` | Create a purchase order |
| GET | `/purchase-orders/<id>` | Get one purchase order |
| PUT | `/purchase-orders/<id>/receive` | Receive a purchase order (optional `received_quantity`, `discrepancy_note`, `status`, `confirm`) |

## Tests

```bash
pytest
```

## Assignment 4: End-to-End Testing and Docker

### Install the browser-testing dependencies

Activate the virtual environment described above, then install the project
requirements and the Chromium browser used by Playwright:

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

### Run the application and E2E tests locally

Start the Flask application in one terminal from the `inventory-management`
folder:

```bash
python run.py
```

In a second terminal, from the same folder, run the browser tests:

```bash
python -m pytest tests/e2e -v --headed
```

The E2E tests use `http://127.0.0.1:5000` by default. To target a different
host, set the `BASE_URL` environment variable before running pytest. For
example, in PowerShell:

```powershell
$env:BASE_URL = "http://127.0.0.1:5000"
python -m pytest tests/e2e -v --headed
```

### Build and run the Docker image

Run these commands from the `inventory-management` folder:

```bash
docker build -t cisc327-a4 .
docker run --rm -p 5000:5000 cisc327-a4
```

The application is available at `http://127.0.0.1:5000` while the container is
running. The foreground container can be stopped with `Ctrl+C`. To run it in
the background instead:

```bash
docker run --rm -d --name cisc327-a4-container -p 5000:5000 cisc327-a4
```

Stop the background container with:

```bash
docker stop cisc327-a4-container
```

### Run the same E2E tests against Docker

Stop the local Flask server first so port 5000 is available. Start the Docker
container using the command above. In a second terminal, from the
`inventory-management` folder, run the unchanged E2E suite:

```bash
python -m pytest tests/e2e -v --headed
```

The tests use the same default URL, so the same test files can verify both the
local application and the containerized application. Confirm that all four
group scenarios pass in both environments and record any differences in the
assignment report.

### Publish the image to Docker Hub

Create or sign in to a Docker Hub account, then replace `<dockerhub-username>`
with the account name:

```bash
docker login
docker tag cisc327-a4 <dockerhub-username>/cisc327-a4:latest
docker push <dockerhub-username>/cisc327-a4:latest
```

Include the public Docker Hub repository URL in the group report. Do not put
Docker credentials, API keys, or other secrets in the image or repository.

### Important: in-memory data

This application stores its data in memory. Products, suppliers, and
transactions created while it is running are lost when the Flask process or
container stops. Each E2E test creates the data it needs and must not depend on
records left by another test.
