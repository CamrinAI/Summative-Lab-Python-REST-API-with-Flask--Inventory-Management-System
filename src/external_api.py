import requests
from typing import Optional, Dict

BASE_URL = "https://world.openfoodfacts.net/api/v2/product"
AUTH = ("off", "off")


def fetch_product_details(barcode: Optional[str] = None, name: Optional[str] = None) -> Optional[Dict]:
    """
    Fetch product details from OpenFoodFacts by barcode or name.
    If name is provided, this implementation attempts a simple search via the product endpoint
    using a barcode-like query; for robust search, the OFF search API can be used.
    """
    if barcode:
        url = f"{BASE_URL}/{barcode}.json"
        resp = requests.get(url, auth=AUTH, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        product = data.get("product")
        if not product:
            return None
        return {
            "barcode": product.get("code"),
            "product_name": product.get("product_name"),
            "brands": product.get("brands"),
            "quantity": product.get("quantity"),
            "categories": product.get("categories"),
        }
    # Fallback simple name search using 'product_name' in response of a known sample (placeholder)
    if name:
        # OFF search endpoint example: https://world.openfoodfacts.org/cgi/search.pl
        search_url = "https://world.openfoodfacts.org/cgi/search.pl"
        params = {"search_terms": name, "search_simple": 1, "json": 1}
        resp = requests.get(search_url, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        products = data.get("products", [])
        if not products:
            return None
        product = products[0]
        return {
            "barcode": product.get("code"),
            "product_name": product.get("product_name"),
            "brands": product.get("brands"),
            "quantity": product.get("quantity"),
            "categories": product.get("categories"),
        }
    return None
