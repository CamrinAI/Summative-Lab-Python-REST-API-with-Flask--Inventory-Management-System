# Inventory Management System (Flask)

A tiny guide to set up and use the app.

You have been hired by a small retail company to develop an inventory management system. This system will allow employees to add, edit, view, and delete inventory items. Additionally, the system will fetch real-time product data from an external API (e.g., OpenFoodFacts API) to supplement product details.

You are tasked with creating an administrator portal for an e-commerce website which will include.

A Flask-based REST API with CRUD operations for managing inventory.
An external API integration to fetch product details by barcode or name.
A CLI-based interface to interact with the API.
Unit tests to validate functionality and interactions.


- Requirements: Python 3.10+, macOS, zsh
- Install deps:
  - python3 -m venv .venv
  - source .venv/bin/activate
  - pip install -r requirements.txt

Run the API:
- python src/app.py
- Base URL: http://127.0.0.1:5000

API endpoints:
- GET /inventory
- GET /inventory/<id>
- POST /inventory { name, price, stock }
- PATCH /inventory/<id> { name?, price?, stock? }
- DELETE /inventory/<id>
- GET /inventory/search?barcode=3274080005003 or name=milk

Examples (curl):
- List: curl http://127.0.0.1:5000/inventory
- Create: curl -X POST -H "Content-Type: application/json" -d '{"name":"Milk","price":2.99,"stock":10}' http://127.0.0.1:5000/inventory
- Update: curl -X PATCH -H "Content-Type: application/json" -d '{"price":3.49}' http://127.0.0.1:5000/inventory/1
- Delete: curl -X DELETE http://127.0.0.1:5000/inventory/1
- Search: curl "http://127.0.0.1:5000/inventory/search?barcode=3274080005003"

CLI usage (requires API running):
- python src/cli.py add --name "Milk" --price 2.99 --stock 10
- python src/cli.py list
- python src/cli.py get --id 1
- python src/cli.py update --id 1 --price 3.49 --stock 8
- python src/cli.py delete --id 1
- python src/cli.py search --barcode 3274080005003

Run tests:
- pytest -q




