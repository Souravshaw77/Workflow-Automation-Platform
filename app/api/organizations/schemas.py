from marshmallow import Schema, fields, validate


class CreateOrganizationSchema(Schema):

    name = fields.Str(
        required=True,
        validate=validate.Length(min=3, max=100),
    )

    slug = fields.Str(
        required=True,
        validate=validate.Length(min=3, max=100),
    )

    description = fields.Str(
        required=False,
        allow_none=True,
    )

    logo_url = fields.Str(
        required=False,
        allow_none=True,
    )
class UpdateOrganizationSchema(Schema):

    name = fields.Str(
        required=False,
        validate=validate.Length(min=3, max=100),
    )

    description = fields.Str(
        required=False,
        allow_none=True,
    )

    logo_url = fields.Str(
        required=False,
        allow_none=True,
    )