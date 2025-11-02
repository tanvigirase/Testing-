from . import db
from sqlalchemy import Column, Integer, String, Float, Boolean

class Product(db.Model):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    category = Column(String(80), nullable=False)
    price = Column(Float, nullable=False)
    in_stock = Column(Boolean, default=True)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "in_stock": self.in_stock
        }

    @classmethod
    def create(cls, session, **kwargs):
        p = cls(**kwargs)
        session.add(p)
        session.commit()
        return p

    @classmethod
    def read(cls, session, product_id):
        return session.get(cls, product_id)


    @classmethod
    def update(cls, session, product_id, **kwargs):
        p = session.query(cls).get(product_id)
        if not p:
            return None
        for k, v in kwargs.items():
            if hasattr(p, k):
                setattr(p, k, v)
        session.commit()
        return p

    @classmethod
    def delete(cls, session, product_id):
        p = session.query(cls).get(product_id)
        if not p:
            return False
        session.delete(p)
        session.commit()
        return True

    @classmethod
    def list_all(cls, session):
        return session.query(cls).all()

    @classmethod
    def find_by_name(cls, session, name):
        return session.query(cls).filter(cls.name.ilike(f"%{name}%")).all()

    @classmethod
    def find_by_category(cls, session, category):
        return session.query(cls).filter(cls.category == category).all()

    @classmethod
    def find_by_availability(cls, session, in_stock=True):
        return session.query(cls).filter(cls.in_stock == in_stock).all()
