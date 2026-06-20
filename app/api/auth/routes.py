from flask import Blueprint, request

from marshmallow import ValidationError

from app.api.auth.schemas import RegisterSchema
from app.services.auth_service import AuthService
from app.utils.response import (
    success_response,
    error_response,
)

auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/api/v1/auth",
)

register_schema = RegisterSchema()


@auth_bp.post("/register")
def register():

    try:
        data = register_schema.load(request.get_json())

    except ValidationError as err:
        return error_response(
            "Validation failed",
            err.messages,
            400,
        )

    user, error = AuthService.register(data)

    if error:
        return error_response(error, status_code=409)

    return success_response(
        "User registered successfully",
        {
            "id": user.id,
            "name": user.name,
            "email": user.email,
        },
        201,
    )