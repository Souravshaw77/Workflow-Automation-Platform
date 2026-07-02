from flask import Blueprint

from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity,
)

from app.services.execution_service import (
    ExecutionService,
)

from app.utils.response import success_response

execution_bp = Blueprint(
    "executions",
    __name__,
    url_prefix="/api/v1/executions",
)

@execution_bp.post("/<int:workflow_id>/execute")
@jwt_required()
def execute_workflow(workflow_id):

    execution = ExecutionService.execute(
        workflow_id,
        int(get_jwt_identity()),
    )

    return success_response(
    "Workflow executed successfully",
    {
        "execution_id": execution.id,
        "status": execution.status.value,
    },
)
@execution_bp.get("")
@jwt_required()
def get_executions():

    executions = ExecutionService.get_all(
        int(get_jwt_identity())
    )

    return success_response(
        "Executions fetched successfully",
        executions,
    )
@execution_bp.get("/<int:execution_id>")
@jwt_required()
def get_execution(execution_id):

    execution = ExecutionService.get(

        execution_id,

        int(get_jwt_identity())

    )

    return success_response(

        "Execution fetched successfully",

        execution,

    )