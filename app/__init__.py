from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app(test_config=None):
    app = Flask(__name__)
    if test_config:
        app.config.update(test_config)
    else:
        app.config.from_mapping(
            SQLALCHEMY_DATABASE_URI="sqlite:///app.db",
            SQLALCHEMY_TRACK_MODIFICATIONS=False,
        )

    db.init_app(app)

    from .service.routes import products_bp
    app.register_blueprint(products_bp, url_prefix="/products")

    with app.app_context():
        db.create_all()

    return app
