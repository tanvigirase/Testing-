import factory
from faker import Faker
from app.models import Product
from app import db

fake = Faker()

class ProductFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Product
        sqlalchemy_session = db.session
        sqlalchemy_session_persistence = "flush"

    name = factory.LazyAttribute(lambda _: fake.word().title())
    category = factory.LazyAttribute(lambda _: fake.random_element(elements=("Electronics","Books","Toys","Clothing")))
    price = factory.LazyAttribute(lambda _: round(fake.pyfloat(left_digits=3, right_digits=2, positive=True),2))
    in_stock = factory.LazyAttribute(lambda _: fake.boolean(chance_of_getting_true=80))
