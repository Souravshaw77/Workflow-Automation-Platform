import resend

from app.config import Config
from app.executors.base_executor import BaseExecutor


resend.api_key = Config.RESEND_API_KEY


class EmailExecutor(BaseExecutor):

    def execute(self, node, context):

        data = node.get("data", {})

        response = resend.Emails.send({
            "from": "FlowForge <onboarding@resend.dev>",
            "to": data["to"],
            "subject": data["subject"],
            "html": data["body"],
        })

        return {
            "success": True,
            "email_id": response["id"],
        }