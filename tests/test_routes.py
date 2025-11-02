from app.models import Product
from tests.factories import ProductFactory

def test_create_and_read(client, session):
    payload = {"name":"ApiTest","category":"Toys","price":10.0,"in_stock":True}
    r = client.post("/products/", json=payload)
    assert r.status_code == 201
    pid = r.get_json()["id"]
    r2 = client.get(f"/products/{pid}")
    assert r2.status_code == 200

def test_update_and_delete(client, session):
    p = Product.create(session, name="X", category="C", price=1.0)
    r = client.put(f"/products/{p.id}", json={"name":"Y"})
    assert r.status_code == 200
    r2 = client.delete(f"/products/{p.id}")
    assert r2.status_code == 200

def test_search(client, session):
    ProductFactory.create_batch(2)
    Product.create(session, name="FindMe", category="Search", price=4.0)
    r = client.get("/products/search?name=FindMe")
    assert r.status_code == 200
