import time

from app.executors.base_executor import BaseExecutor


class DelayExecutor(BaseExecutor):

    def execute(self, node, context):

        data = node.get("data", {})

        seconds = data.get("seconds", 1)
        print(f"Waiting {seconds} second(s)...")
        print("Delay completed.")

        time.sleep(seconds)

        return {
            "success": True,
            "output": f"Delayed for {seconds} second(s)"
        }