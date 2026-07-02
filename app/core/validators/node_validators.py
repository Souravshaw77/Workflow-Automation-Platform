class NodeValidator:

    @staticmethod
    def validate(node):

        node_type = node["type"]

        if node_type == "manual":
            NodeValidator.validate_manual(node)

        elif node_type == "http_request":
            NodeValidator.validate_http_request(node)

        elif node_type == "email":
            NodeValidator.validate_email(node)

        elif node_type == "delay":
            NodeValidator.validate_delay(node)
    @staticmethod
    def validate_manual(node):
        return
    @staticmethod
    def validate_http_request(node):

        data = node.get("data", {})

        if "url" not in data:
            raise ValueError(
                "HTTP Request node requires url."
            )

        if "method" not in data:
            raise ValueError(
                "HTTP Request node requires method."
            )

        allowed = [
            "GET",
            "POST",
            "PUT",
            "PATCH",
            "DELETE",
        ]

        if data["method"] not in allowed:
            raise ValueError(
                "Invalid HTTP method."
            )
    @staticmethod
    def validate_delay(node):

        data = node.get("data", {})

        if "seconds" not in data:
            raise ValueError(
                "Delay node requires seconds."
            )
        if not isinstance(data["seconds"], int):
            raise ValueError(
            "Delay seconds must be an integer."
        )

        if data["seconds"] <= 0:
            raise ValueError(
                "Delay must be positive."
            )
    @staticmethod
    def validate_email(node):

        data = node.get("data", {})

        required = [
        "to",
        "subject",
        "body",
    ]

        for field in required:

            if field not in data:
                raise ValueError(
                f"Email node requires {field}."
            )