from flask import Blueprint, request

from marshmallow import ValidationError

from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity,
)

from app.api.workflows.schemas import (
    CreateWorkflowSchema,
    UpdateWorkflowSchema,
)

from app.services.workflow_service import (
    WorkflowService,
)

from app.utils.response import (
    success_response,
    error_response,
)
from app.api.workflows.schemas import (
    CreateWorkflowSchema,
    UpdateWorkflowSchema,
    WorkflowDefinitionSchema,
)
definition_schema = WorkflowDefinitionSchema()

workflow_bp = Blueprint(
    "workflows",
    __name__,
    url_prefix="/api/v1/workflows",
)

create_schema = CreateWorkflowSchema()


@workflow_bp.post("")
@jwt_required()
def create_workflow():

    try:
        json_data = request.get_json() or {}

        data = create_schema.load(json_data)

    except ValidationError as err:

        return error_response(
            "Validation failed",
            err.messages,
            400,
        )

    workflow = WorkflowService.create(
        data,
        int(get_jwt_identity()),
    )

    return success_response(
        "Workflow created successfully",
        {
            "id": workflow.id,
            "name": workflow.name,
            "status": workflow.status.value,
            "trigger_type": workflow.trigger_type.value,
            "version": workflow.version,
        },
        201,
    )
@workflow_bp.get("")
@jwt_required()
def get_workflows():

    workflows = WorkflowService.get_all(
        int(get_jwt_identity())
    )

    return success_response(
        "Workflows fetched successfully",
        [
            {
                "id": workflow.id,
                "name": workflow.name,
                "description": workflow.description,
                "status": workflow.status.value,
                "trigger_type": workflow.trigger_type.value,
                "version": workflow.version,
                "created_at": workflow.created_at.isoformat(),
            }
            for workflow in workflows
        ],
    )
@workflow_bp.get("/<int:workflow_id>")
@jwt_required()
def get_workflow(workflow_id):

    workflow = WorkflowService.get(
        workflow_id,
        int(get_jwt_identity()),
    )

    return success_response(
        "Workflow fetched successfully",
        {
            "id": workflow.id,
            "name": workflow.name,
            "description": workflow.description,
            "status": workflow.status.value,
            "trigger_type": workflow.trigger_type.value,
            "version": workflow.version,
            "workflow_definition": workflow.workflow_definition,
            "created_at": workflow.created_at.isoformat(),
            "updated_at": workflow.updated_at.isoformat(),
        },
    )
update_schema = UpdateWorkflowSchema()


@workflow_bp.patch("/<int:workflow_id>")
@jwt_required()
def update_workflow(workflow_id):

    try:
        data = update_schema.load(
            request.get_json() or {}
        )

    except ValidationError as err:

        return error_response(
            "Validation failed",
            err.messages,
            400,
        )

    workflow = WorkflowService.update(
        workflow_id,
        int(get_jwt_identity()),
        data,
    )

    return success_response(
        "Workflow updated successfully",
        {
            "id": workflow.id,
            "name": workflow.name,
            "description": workflow.description,
            "status": workflow.status.value,
            "trigger_type": workflow.trigger_type.value,
            "version": workflow.version,
        },
    )
@workflow_bp.delete("/<int:workflow_id>")
@jwt_required()
def delete_workflow(workflow_id):

    WorkflowService.delete(
        workflow_id,
        int(get_jwt_identity()),
    )

    return success_response(
        "Workflow deleted successfully",
        None,
    )
@workflow_bp.put("/<int:workflow_id>/definition")
@jwt_required()
def save_workflow_definition(workflow_id):

    try:

        data = definition_schema.load(
            request.get_json() or {}
        )

    except ValidationError as err:

        return error_response(
            "Validation failed",
            err.messages,
            400,
        )

    workflow = WorkflowService.save_definition(
        workflow_id,
        int(get_jwt_identity()),
        data["workflow_definition"],
    )

    return success_response(
        "Workflow definition saved successfully",
        {
            "id": workflow.id,
            "workflow_definition": workflow.workflow_definition,
        },
    )