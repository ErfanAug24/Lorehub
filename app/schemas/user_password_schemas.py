from marshmallow import Schema, fields, validate
from ..extensions import ma


class UserPasswordSchema(ma.SQLAlchemySchema):
    class Meta:
        load_instance = True  # Allow deserialization into UserPasswordModel

    id = fields.Integer(dump_only=True)
    user_id = fields.Integer(required=True)
    password_hash = fields.String(required=True, validate=validate.Length(min=8))
    user = fields.Nested("UserSchema", dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
