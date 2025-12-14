from unittest.mock import patch
from src.external_api import fetch_product_details

@patch("src.external_api.requests.get")
def test_fetch_by_barcode(mock_get):
    mock_get.return_value.json.return_value = {"product": {"code": "123", "product_name": "Test", "brands": "Brand", "quantity": "1L", "categories": "Milk"}}
    mock_get.return_value.raise_for_status.return_value = None
    data = fetch_product_details(barcode="123")
    assert data["barcode"] == "123"

@patch("src.external_api.requests.get")
def test_fetch_by_name(mock_get):
    mock_get.return_value.json.return_value = {"products": [{"code": "321", "product_name": "Test2", "brands": "B", "quantity": "500g", "categories": "Food"}]}
    mock_get.return_value.raise_for_status.return_value = None
    data = fetch_product_details(name="milk")
    assert data["barcode"] == "321"
