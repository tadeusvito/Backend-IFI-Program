from marshmallow import Schema, fields, validate

class ProductSchema(Schema):
    name = fields.Str(required=True)
    price = fields.Float(required=True, validate=validate.Range(min=0.01))
    stock = fields.Int(required=True, validate=validate.Range(min=0))
