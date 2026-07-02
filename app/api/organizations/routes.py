from flask import Blueprint, request

from marshmallow import ValidationError

from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity,
)

from app.api.organizations.schemas import (
    CreateOrganizationSchema,
    UpdateOrganizationSchema,
)

from app.services.organization_service import (
    OrganizationService,
)

from app.utils.response import (
    success_response,
    error_response,
)

organization_bp = Blueprint(
    "organizations",
    __name__,
    url_prefix="/api/v1/organizations",
)

create_schema = CreateOrganizationSchema()
update_schema = UpdateOrganizationSchema()


@organization_bp.post("")
@jwt_required()
def create_organization():

    try:
        json_data = request.get_json() or {}
        data = create_schema.load(json_data)

    except ValidationError as err:
        return error_response(
            "Validation failed",
            err.messages,
            400,
        )

    current_user_id = int(get_jwt_identity())

    organization = OrganizationService.create(
        data,
        current_user_id,
    )

    return success_response(
        "Organization created successfully",
        {
            "id": organization.id,
            "name": organization.name,
            "slug": organization.slug,
        },
        201,
    )


@organization_bp.get("")
@jwt_required()
def get_my_organization():

    current_user_id = int(get_jwt_identity())

    organization = OrganizationService.get_my_organization(
        current_user_id
    )

    return success_response(
        "Organization fetched successfully",
        {
            "id": organization.id,
            "name": organization.name,
            "slug": organization.slug,
            "description": organization.description,
            "logo_url": organization.logo_url,
            "owner_id": organization.owner_id,
            "is_active": organization.is_active,
        },
    )


@organization_bp.patch("")
@jwt_required()
def update_organization():

    try:
        json_data = request.get_json() or {}
        data = update_schema.load(json_data)

    except ValidationError as err:
        return error_response(
            "Validation failed",
            err.messages,
            400,
        )

    if not data:
        return error_response(
            "No fields provided for update",
            status_code=400,
        )

    current_user_id = int(get_jwt_identity())

    organization = OrganizationService.update(
        current_user_id,
        data,
    )

    return success_response(
        "Organization updated successfully",
        {
            "id": organization.id,
            "name": organization.name,
            "slug": organization.slug,
            "description": organization.description,
            "logo_url": organization.logo_url,
            "owner_id": organization.owner_id,
            "is_active": organization.is_active,
        },
    )
@organization_bp.delete("")
@jwt_required()
def delete_organization():

    current_user_id = int(get_jwt_identity())

    OrganizationService.delete(
        current_user_id
    )

    return success_response(
        "Organization deleted successfully"
    )
