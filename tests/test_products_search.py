from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_search_products_by_category_ids():
    response = client.get("/products/search", params={"categoryId": [1, 2]})

    assert response.status_code == 200
    products = response.json()
    assert isinstance(products, list)
    assert products

    categories = {product["category_id"] for product in products}
    assert categories.issubset({1, 2})


def test_search_products_returns_all_matches_by_default():
    response = client.get("/products/search")
    limited_response = client.get("/products/search", params={"limit": 10})

    assert response.status_code == 200
    assert limited_response.status_code == 200
    assert len(response.json()) >= len(limited_response.json())
    assert len(response.json()) > 10


def test_get_products_returns_all_products_by_default():
    response = client.get("/products")
    limited_response = client.get("/products", params={"limit": 10})

    assert response.status_code == 200
    assert limited_response.status_code == 200
    assert len(response.json()) >= len(limited_response.json())
    assert len(response.json()) > 10


def test_get_products_filters_by_product_ids():
    response = client.get("/products", params={"productIds": [1, 2]})

    assert response.status_code == 200
    products = response.json()
    assert isinstance(products, list)
    assert products
    assert {product["id"] for product in products}.issubset({1, 2})
