from flask import Blueprint, request

from marshmallow import ValidationError

from app.api.auth.schemas import RegisterSchema
from app.services.auth_service import AuthService
from app.utils.response import (
    success_response,
    error_response,
)
from app.api.auth.schemas import (
    RegisterSchema,
    LoginSchema,
)
from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity,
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

    user = AuthService.register(data)

    return success_response(
    "User registered successfully",
    {
        "id": user.id,
        "name": user.name,
        "email": user.email,
    },
    201,
)
login_schema = LoginSchema()
@auth_bp.post("/login")
def login():

    try:
        data = login_schema.load(
            request.get_json()
        )

    except ValidationError as err:
        return error_response(
            "Validation failed",
            err.messages,
            400,
        )

    result = AuthService.login(data)

    return success_response(
        "Login successful",
        result,
    )
@auth_bp.post("/refresh")
@jwt_required(refresh=True)
def refresh():

    user_id = get_jwt_identity()

    token = AuthService.refresh(user_id)

    return success_response(
        "Token refreshed successfully",
        token
    )
@auth_bp.get("/me")
@jwt_required()
def me():

    user_id = get_jwt_identity()

    data = AuthService.get_current_user(user_id)

    return success_response(
        "Current user fetched successfully",
        data,
    )
@auth_bp.post("/logout")
@jwt_required()
def logout():
    return success_response("Logout successful")