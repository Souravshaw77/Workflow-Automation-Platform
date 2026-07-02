from app.models.organization import Organization
from app.models.organization_member import OrganizationMember
from app.models.enums import OrganizationRole
from app.core.exceptions import ResourceNotFoundException
from app.repositories.organization_repository import (
    OrganizationRepository,
)

from app.core.exceptions import (
    OrganizationAlreadyExistsException,
)


class OrganizationService:

    @staticmethod
    def create(data, owner_id):

        existing = OrganizationRepository.get_by_slug(
            data["slug"]
        )

        if existing:
            raise OrganizationAlreadyExistsException()

        try:

            organization = Organization(
                name=data["name"],
                slug=data["slug"],
                description=data.get("description"),
                logo_url=data.get("logo_url"),
                owner_id=owner_id,
            )

            OrganizationRepository.create(
                organization
            )

            member = OrganizationMember(
                organization_id=organization.id,
                user_id=owner_id,
                role=OrganizationRole.OWNER,
            )

            OrganizationRepository.add_member(member)

            OrganizationRepository.commit()

            return organization

        except Exception:

            OrganizationRepository.rollback()

            raise
    @staticmethod
    def get_my_organization(owner_id):

        organization = OrganizationRepository.get_by_owner_id(owner_id)

        if not organization:
            raise ResourceNotFoundException("Organization not found")

        return organization
    @staticmethod
    def update(owner_id, data):

        organization = OrganizationRepository.get_by_owner_id(owner_id)

        if not organization:
            raise ResourceNotFoundException("Organization not found")

        if "name" in data:
            organization.name = data["name"]

        if "description" in data:
            organization.description = data["description"]

        if "logo_url" in data:
            organization.logo_url = data["logo_url"]

        OrganizationRepository.update()

        return organization
    @staticmethod
    def delete(owner_id):

        organization = OrganizationRepository.get_by_owner_id(
        owner_id
        )

        if not organization:
            raise ResourceNotFoundException(
            "Organization not found"
            )

        OrganizationRepository.delete(
        organization
        )