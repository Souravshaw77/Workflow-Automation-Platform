from flask import Flask
from app import models
from app.config import Config
from app.api.auth.routes import auth_bp
from app.extensions import (
    db,
    migrate,
    jwt,
    bcrypt
)


def create_app():

    app = Flask(__name__)
    app.config.from_object(Config)
    app.register_blueprint(auth_bp)
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    bcrypt.init_app(app)
    @app.route("/")
    def home():
        return {
            "message": "Welcome to FlowForge API"
        }
    return app