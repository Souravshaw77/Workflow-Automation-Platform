from app.executors.base_executor import BaseExecutor


class ManualExecutor(BaseExecutor):

    def execute(self, node, context):

        return {
            "success": True,
            "output": {
                "message": "Manual trigger executed successfully"
            }
        }