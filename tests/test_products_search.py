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
