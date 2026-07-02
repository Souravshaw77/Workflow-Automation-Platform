from app.extensions import db
from app.models.execution_log import ExecutionLog


class ExecutionLogRepository:

    @staticmethod
    def create(log):

        db.session.add(log)

        db.session.commit()

        return log