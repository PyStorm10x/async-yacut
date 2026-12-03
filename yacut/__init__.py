from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect

from settings import DATABASE_URI, DISK_TOKEN, SECRET_KEY

db = SQLAlchemy()
csrf = CSRFProtect()


def create_app():
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=SECRET_KEY,
        SQLALCHEMY_DATABASE_URI=DATABASE_URI,
        DISK_TOKEN=DISK_TOKEN,
    )
    db.init_app(app)
    csrf.init_app(app)

    from yacut.views import yacut_bp
    from yacut.api_views import api_bp
    from yacut.error_handlers import register_error_handlers

    csrf.exempt(api_bp)
    app.register_blueprint(yacut_bp)
    app.register_blueprint(api_bp)
    register_error_handlers(app)

    return app


app = create_app()
