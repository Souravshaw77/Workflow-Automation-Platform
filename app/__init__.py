from flask import Flask
from app import models
from app.config import Config
from app.api.auth.routes import auth_bp
from app.core.error_handlers import register_error_handlers
from app.core.jwt_handlers import register_jwt_callbacks
from app.api.workflows.routes import workflow_bp
from app.api.organizations.routes import organization_bp
from app.api.executions.routes import execution_bp
from app.routes.frontend import frontend_bp
from app.api.dashboard.routes import dashboard_bp
from app.models.execution_log import ExecutionLog
from app.extensions import (
    db,
    migrate,
    jwt,
    bcrypt
)


def create_app():

    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    register_jwt_callbacks(jwt)
    bcrypt.init_app(app)
    app.register_blueprint(auth_bp)
    app.register_blueprint(organization_bp)
    app.register_blueprint(workflow_bp)
    app.register_blueprint(execution_bp)
    app.register_blueprint(frontend_bp)
    app.register_blueprint(dashboard_bp)
    register_error_handlers(app)
    @app.route("/")
    def home():
        return {
            "message": "Welcome to FlowForge API"
        }
    return app