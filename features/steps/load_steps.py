from behave import given
from app import create_app, db
from app.models import Product

app = create_app({"SQLALCHEMY_DATABASE_URI": "sqlite:///bdd.db", "TESTING": True})

@given('the database has {n:d} products')
def step_impl(context, n):
    with app.app_context():
        db.drop_all()
        db.create_all()
        for i in range(n):
            Product.create(db.session, name=f"BDD{i}", category="Test", price=1.0+i, in_stock=True)
