from flask import jsonify


def register_jwt_callbacks(jwt):

    @jwt.unauthorized_loader
    def unauthorized_callback(message):
        return (
            jsonify({
                "success": False,
                "message": message,
            }),
            401,
        )

    @jwt.invalid_token_loader
    def invalid_token_callback(message):
        return (
            jsonify({
                "success": False,
                "message": message,
            }),
            422,
        )

    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return (
            jsonify({
                "success": False,
                "message": "Token has expired",
            }),
            401,
        )

    @jwt.revoked_token_loader
    def revoked_token_callback(jwt_header, jwt_payload):
        return (
            jsonify({
                "success": False,
                "message": "Token has been revoked",
            }),
            401,
        )

    @jwt.needs_fresh_token_loader
    def fresh_token_callback(jwt_header, jwt_payload):
        return (
            jsonify({
                "success": False,
                "message": "Fresh token required",
            }),
            401,
        )