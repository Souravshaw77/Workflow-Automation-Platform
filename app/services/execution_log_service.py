from datetime import datetime

from app.models.execution_log import ExecutionLog

from app.repositories.execution_log_repository import (
    ExecutionLogRepository,
)


class ExecutionLogService:

    @staticmethod
    def create(
        execution_id,
        node,
        result,
    ):

        success = result.get("success", False)

        log = ExecutionLog(

            execution_id=execution_id,

            node_id=node["id"],

            node_type=node["type"],

            status="SUCCESS" if success else "FAILED",

            output=str(result) if success else None,

            error=None if success else str(result),

            started_at=datetime.utcnow(),

            completed_at=datetime.utcnow(),

        )

        return ExecutionLogRepository.create(log)