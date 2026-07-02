from app.models.execution import Execution
from app.models.enums import ExecutionStatus

from app.repositories.execution_repository import (
    ExecutionRepository,
)

from app.services.workflow_service import (
    WorkflowService,
)

from app.executors.manual_executor import (
    ManualExecutor,
)

from app.executors.http_executor import (
    HttpExecutor,
)
from app.executors.condition_executor import (
    ConditionExecutor,
)
from app.executors.executor_factory import (
    ExecutorFactory,
)
from app.core.exceptions import (
    ResourceNotFoundException,
)
from app.services.execution_log_service import (
    ExecutionLogService,
)

class ExecutionService:
    @staticmethod
    def execute(workflow_id, current_user_id):

        workflow = WorkflowService.get(
        workflow_id,
        current_user_id,
    )

        execution = Execution(
        workflow_id=workflow.id,
        user_id=current_user_id,
        status=ExecutionStatus.RUNNING,
    )

        execution = ExecutionRepository.create(
        execution
    )

        workflow_json = workflow.workflow_definition
        print("=" * 50)
        print("WORKFLOW JSON")
        print(workflow_json)
        print("=" * 50)

        context = {}
        print("NODES:")
        for node in workflow_json.get("nodes", []):

            node_type = node["type"]

            executor = ExecutorFactory.get(node_type)

            result = executor.execute(
            node,
            context,
        )

            context[node["id"]] = result
            ExecutionLogService.create(

                execution.id,

                node,

                result,

        )

            if node_type == "condition":

                if not result["result"]:

                    execution.status = ExecutionStatus.FAILED

                    ExecutionRepository.update()

                    print(context)

                    return execution

        print(context)

        execution.status = ExecutionStatus.SUCCESS

        ExecutionRepository.update()

        return execution
    @staticmethod
    def get_all(current_user_id):

        executions = ExecutionRepository.get_all_by_user(
        current_user_id
    )

        result = []

        for execution in executions:

            result.append({

            "id": execution.id,

            "workflow_name":
            execution.workflow.name,

            "status":
            execution.status.value,

            "started_at":
            execution.started_at.strftime(
                "%d %b %Y %H:%M"
            )
            if execution.started_at
            else "-"

        })

        return result
    @staticmethod
    def get(execution_id, current_user_id):

        execution = ExecutionRepository.get_by_id(execution_id)

        if not execution:
            raise ResourceNotFoundException(
            "Execution not found"
        )

        if execution.user_id != current_user_id:
            raise ResourceNotFoundException(
            "Execution not found"
        )

        return {
        "id": execution.id,

        "workflow_name": execution.workflow.name,

        "status": execution.status.value,

        "started_at": execution.started_at.strftime(
            "%d %b %Y %H:%M:%S"
        ),

        "completed_at": (
            execution.completed_at.strftime(
                "%d %b %Y %H:%M:%S"
            )
            if execution.completed_at
            else "-"
        ),

        "logs": [
            {
                "node_id": log.node_id,
                "node_name": log.node_type,
                "status": log.status,
                "output": log.output,
                "error": log.error,
                "started_at": log.started_at.strftime(
                    "%d %b %Y %H:%M:%S"
                ),
                "completed_at": (
                    log.completed_at.strftime(
                        "%d %b %Y %H:%M:%S"
                    )
                    if log.completed_at
                    else "-"
                ),
            }
            for log in execution.logs
        ]
    }