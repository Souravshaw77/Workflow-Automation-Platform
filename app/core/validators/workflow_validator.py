from app.core.validators.node_validators import (
    NodeValidator,
)
class WorkflowValidator:

    SUPPORTED_NODE_TYPES = {
        "manual",
        "webhook",
        "schedule",
        "http_request",
        "condition",
        "delay",
        "email",
    }

    @staticmethod
    def validate(workflow_definition):

        if not isinstance(workflow_definition, dict):
            raise ValueError(
                "Workflow definition must be an object."
            )

        nodes = workflow_definition.get("nodes")
        edges = workflow_definition.get("edges")

        if nodes is None:
            raise ValueError(
                "Workflow must contain nodes."
            )

        if edges is None:
            raise ValueError(
                "Workflow must contain edges."
            )

        node_ids = WorkflowValidator.validate_nodes(
            nodes
        )

        WorkflowValidator.validate_edges(
            edges,
            node_ids,
        )
    @staticmethod
    def validate_nodes(nodes):

        if not isinstance(nodes, list):
            raise ValueError(
                "Nodes must be a list."
            )

        ids = set()

        for node in nodes:

            if "id" not in node:
                raise ValueError(
                    "Every node requires an id."
                )

            if node["id"] in ids:
                raise ValueError(
                    "Duplicate node id found."
                )

            ids.add(node["id"])
            NodeValidator.validate(node)

            if "type" not in node:
                raise ValueError(
                    "Every node requires a type."
                )

            if (
                node["type"]
                not in WorkflowValidator.SUPPORTED_NODE_TYPES
            ):
                raise ValueError(
                    f"Unsupported node type: {node['type']}"
                )

        return ids
    @staticmethod
    def validate_edges(edges, node_ids):

        if not isinstance(edges, list):
            raise ValueError(
                "Edges must be a list."
            )

        for edge in edges:

            if edge["source"] not in node_ids:
                raise ValueError(
                    "Invalid source node."
                )

            if edge["target"] not in node_ids:
                raise ValueError(
                    "Invalid target node."
                )
        