from flask import jsonify

from app.core.exceptions import AppException


def register_error_handlers(app):

    @app.errorhandler(AppException)
    def handle_app_exception(error):
        return (
            jsonify(
                {
                    "success": False,
                    "message": error.message,
                }
            ),
            error.status_code,
        )

    @app.errorhandler(404)
    def handle_not_found(error):
        return (
            jsonify(
                {
                    "success": False,
                    "message": "Resource not found",
                }
            ),
            404,
        )

    @app.errorhandler(500)
    def handle_internal_error(error):
        return (
            jsonify(
                {
                    "success": False,
                    "message": "Internal server error",
                }
            ),
            500,
        )