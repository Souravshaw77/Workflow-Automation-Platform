from app.extensions import db
from app.models.execution import Execution


class ExecutionRepository:

    @staticmethod
    def create(execution):

        db.session.add(execution)
        db.session.commit()

        return execution
    @staticmethod
    def update():

        db.session.commit()
    @staticmethod
    def count_by_organization(organization_id):

        from app.models.workflow import Workflow

        return (
        Execution.query
        .join(
            Workflow,
            Workflow.id == Execution.workflow_id
        )
        .filter(
            Workflow.organization_id == organization_id
        )
        .count()
    )
    @staticmethod
    def get_all_by_user(user_id):

        return (

        Execution.query

        .filter_by(user_id=user_id)

        .order_by(
            Execution.created_at.desc()
        )

        .all()

    )
    @staticmethod
    def get_all_by_user(user_id):

        return (

        Execution.query

        .filter_by(user_id=user_id)

        .order_by(
            Execution.created_at.desc()
        )

        .all()

    )
    @staticmethod
    def get_by_id(execution_id):

        return db.session.get(
        Execution,
        execution_id,
    )