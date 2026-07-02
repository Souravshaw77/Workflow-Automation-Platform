from app.repositories.organization_repository import (
    OrganizationRepository,
)

from app.repositories.workflow_repository import (
    WorkflowRepository,
)

from app.repositories.execution_repository import (
    ExecutionRepository,
)


class DashboardService:

    @staticmethod
    def get_dashboard(current_user_id):

        organization = (
            OrganizationRepository
            .get_by_owner_id(current_user_id)
        )

        workflows = (
            WorkflowRepository
            .get_all_by_organization(
                organization.id
            )
        )

        executions = (
            ExecutionRepository
            .get_all_by_user(
                current_user_id
            )
        )

        successful = len([
            e for e in executions
            if e.status.value == "SUCCESS"
        ])

        success_rate = 0

        if len(executions):

            success_rate = round(
                successful
                * 100
                / len(executions)
            )

        return {

            "workflow_count": len(workflows),

            "execution_count": len(executions),

            "success_rate": success_rate,

            "recent_workflows": [

                {
                    "id": w.id,
                    "name": w.name,
                    "status": w.status.value,
                    "updated_at":
                    w.updated_at.strftime(
                        "%d %b %Y"
                    ),
                }

                for w in workflows[:5]

            ],

            "recent_executions": [

                {
                    "id": e.id,
                    "status": e.status.value,
                    "started_at":
                    e.started_at.strftime(
                        "%d %b %H:%M"
                    )
                    if e.started_at
                    else "-"
                }

                for e in executions[:5]

            ]

        }