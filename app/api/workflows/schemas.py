from marshmallow import Schema, fields, validate


class CreateWorkflowSchema(Schema):

    name = fields.Str(
        required=True,
        validate=validate.Length(min=3, max=150),
    )

    description = fields.Str(
        required=False,
        allow_none=True,
    )
class UpdateWorkflowSchema(Schema):

    name = fields.Str(
        required=False,
        validate=validate.Length(min=3, max=150),
    )

    description = fields.Str(
        required=False,
        allow_none=True,
    )

    trigger_type = fields.Str(
        required=False,
        validate=validate.OneOf(
            ["MANUAL", "WEBHOOK", "SCHEDULE"]
        ),
    )

    status = fields.Str(
        required=False,
        validate=validate.OneOf(
            ["DRAFT", "ACTIVE", "PAUSED", "ARCHIVED"]
        ),
    )
class WorkflowDefinitionSchema(Schema):

    workflow_definition = fields.Dict(
        required=True
    )