from app.executors.base_executor import BaseExecutor


class ConditionExecutor(BaseExecutor):

    def execute(self, node, context):

        data = node.get("data", {})

        source_node = data["source"]

        field = data["field"]

        operator = data["operator"]

        value = data["value"]

        previous_output = context.get(source_node)

        if previous_output is None:
            return {
                "success": False,
                "result": False,
            }

        actual_value = previous_output.get(field)

        if operator == "==":
            result = actual_value == value

        elif operator == "!=":
            result = actual_value != value

        else:
            raise ValueError(
                f"Unsupported operator: {operator}"
            )
        print("CONDITION EXECUTOR")
        print(previous_output)
        print(actual_value)
        print(result)

        return {
            "success": True,
            "result": result,
        }