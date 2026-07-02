from app.extensions import db
from app.models.workflow import Workflow


class WorkflowRepository:

    @staticmethod
    def create(workflow: Workflow):

        db.session.add(workflow)
        db.session.commit()

        return workflow

    @staticmethod
    def get_by_id(workflow_id: int):

        return db.session.get(
            Workflow,
            workflow_id,
        )
    @staticmethod
    def get_all_by_organization(organization_id: int):

        return (
        Workflow.query
        .filter_by(organization_id=organization_id)
        .order_by(Workflow.created_at.desc())
        .all()
    )
    @staticmethod
    def get_by_id(workflow_id: int):

        return db.session.get(
        Workflow,
        workflow_id,
    )
    @staticmethod
    def update():

        db.session.commit()
    @staticmethod
    def delete(workflow):

        db.session.delete(workflow)
        db.session.commit()
    @staticmethod
    def delete(workflow):

        db.session.delete(workflow)
        db.session.commit()
    @staticmethod
    def save_definition():

        db.session.commit()