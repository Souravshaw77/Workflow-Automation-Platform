from app.executors.manual_executor import ManualExecutor
from app.executors.http_executor import HttpExecutor
from app.executors.condition_executor import ConditionExecutor
from app.executors.delay_executor import DelayExecutor
from app.executors.email_executor import EmailExecutor

class ExecutorFactory:

    @staticmethod
    def get(node_type):

        executors = {
            "manual": ManualExecutor,
            "http_request": HttpExecutor,
            "condition": ConditionExecutor,
            "delay": DelayExecutor,
            "email": EmailExecutor,
        }

        executor = executors.get(node_type)

        if executor is None:
            raise ValueError(
                f"Unsupported node type: {node_type}"
            )

        return executor()