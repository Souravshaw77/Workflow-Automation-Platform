from app.extensions import db
from app.models.organization import Organization
from app.models.organization_member import OrganizationMember


class OrganizationRepository:

    @staticmethod
    def get_by_slug(slug: str):
        return Organization.query.filter_by(slug=slug).first()

    @staticmethod
    def get_by_id(organization_id: int):
        return db.session.get(Organization, organization_id)

    @staticmethod
    def create(organization: Organization):
        db.session.add(organization)
        db.session.flush()  # Generate ID without committing
        return organization

    @staticmethod
    def add_member(member: OrganizationMember):
        db.session.add(member)

    @staticmethod
    def commit():
        db.session.commit()

    @staticmethod
    def rollback():
        db.session.rollback()
    @staticmethod
    def get_by_owner_id(owner_id: int):
        return Organization.query.filter_by(owner_id=owner_id).first()
    @staticmethod
    def update():
        db.session.commit()
    @staticmethod
    def delete(organization):
        db.session.delete(organization)
        db.session.commit()
    @staticmethod
    def get_by_owner_id(owner_id: int):
        return Organization.query.filter_by(
            owner_id=owner_id
            ).first()