from app.models import Product
from tests.factories import ProductFactory

def test_create_and_read(session):
    p = Product.create(session, name="Widget", category="Tools", price=9.99, in_stock=True)
    fetched = Product.read(session, p.id)
    assert fetched.name == "Widget"

def test_update(session):
    p = Product.create(session, name="Old", category="Misc", price=1.0)
    updated = Product.update(session, p.id, name="New", price=2.0)
    assert updated.name == "New"
    assert updated.price == 2.0

def test_delete(session):
    p = Product.create(session, name="DelMe", category="Misc", price=3.0)
    Product.delete(session, p.id)
    assert Product.read(session, p.id) is None

def test_list_and_find(session):
    ProductFactory.create_batch(3)
    all_p = Product.list_all(session)
    assert len(all_p) >= 3
    by_name = Product.find_by_name(session, all_p[0].name[:3])
    assert len(by_name) >= 1
