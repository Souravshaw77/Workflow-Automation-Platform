import requests

from app.executors.base_executor import BaseExecutor


class HttpExecutor(BaseExecutor):

    def execute(self, node, context):
        print("HTTP NODE:", node)

        data = node.get("data", {})

        print("DATA:", data)

        method = data["method"]
        url = data["url"]

        data = node.get("data", {})

        method = data["method"]
        url = data["url"]

        response = requests.request(
            method=method,
            url=url,
            timeout=15,
        )

        return {
            "success": response.ok,
            "status_code": response.status_code,
            "output": response.json()
            if "application/json" in response.headers.get(
                "Content-Type", ""
            )
            else response.text,
        }