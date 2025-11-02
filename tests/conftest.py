import pytest
from app import create_app, db as _db
import warnings
warnings.filterwarnings("ignore")

@pytest.fixture(scope="session")
def app():
    cfg = {
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False
    }
    app = create_app(test_config=cfg)
    yield app

@pytest.fixture(scope="session")
def db(app):
    with app.app_context():
        _db.create_all()
        yield _db
        _db.session.remove()
        _db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture(autouse=True)
def session(db):
    connection = db.engine.connect()
    transaction = connection.begin()
    options = dict(bind=connection, binds={})
    sess = db.create_scoped_session(options=options)
    db.session = sess
    yield sess
    transaction.rollback()
    connection.close()
    sess.remove()
