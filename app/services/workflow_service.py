from app.models.workflow import Workflow
from app.models.enums import (
    WorkflowStatus,
    TriggerType,
)

from app.repositories.workflow_repository import (
    WorkflowRepository,
)

from app.repositories.organization_repository import (
    OrganizationRepository,
)

from app.core.exceptions import (
    ResourceNotFoundException,
)
from app.core.validators.workflow_validator import (
    WorkflowValidator,
)


class WorkflowService:

    @staticmethod
    def create(data, current_user_id):

        organization = OrganizationRepository.get_by_owner_id(
            current_user_id
        )

        if not organization:
            raise ResourceNotFoundException(
                "Organization not found"
            )

        workflow = Workflow(
            organization_id=organization.id,
            created_by=current_user_id,
            name=data["name"],
            description=data.get("description"),
            status=WorkflowStatus.DRAFT,
            trigger_type=TriggerType.MANUAL,
            workflow_definition={},
            version=1,
        )

        return WorkflowRepository.create(workflow)

    @staticmethod
    def get_all(current_user_id):

        organization = OrganizationRepository.get_by_owner_id(
            current_user_id
        )

        if not organization:
            raise ResourceNotFoundException(
                "Organization not found"
            )

        return WorkflowRepository.get_all_by_organization(
            organization.id
        )

    @staticmethod
    def get(workflow_id, current_user_id):

        organization = OrganizationRepository.get_by_owner_id(
            current_user_id
        )

        if not organization:
            raise ResourceNotFoundException(
                "Organization not found"
            )

        workflow = WorkflowRepository.get_by_id(
            workflow_id
        )

        if not workflow:
            raise ResourceNotFoundException(
                "Workflow not found"
            )

        if workflow.organization_id != organization.id:
            raise ResourceNotFoundException(
                "Workflow not found"
            )

        return workflow

    @staticmethod
    def update(workflow_id, current_user_id, data):

        workflow = WorkflowService.get(
            workflow_id,
            current_user_id,
        )
        print("=" * 60)
        print("WORKFLOW ID:", workflow.id)
        print("WORKFLOW NAME:", workflow.name)
        print("WORKFLOW JSON:")
        print(workflow.workflow_definition)
        print("=" * 60)

        if "name" in data:
            workflow.name = data["name"]

        if "description" in data:
            workflow.description = data["description"]

        if "status" in data:
            workflow.status = WorkflowStatus(
                data["status"]
            )

        if "trigger_type" in data:
            workflow.trigger_type = TriggerType(
                data["trigger_type"]
            )

        WorkflowRepository.update()

        return workflow
    @staticmethod
    def delete(workflow_id, current_user_id):

        workflow = WorkflowService.get(
        workflow_id,
        current_user_id,
    )

        WorkflowRepository.delete(workflow)
    @staticmethod
    def save_definition(
    workflow_id,
    current_user_id,
    workflow_definition,
):

        workflow = WorkflowService.get(
        workflow_id,
        current_user_id,
    )

        workflow.workflow_definition = workflow_definition

        WorkflowRepository.save_definition()

        return workflow