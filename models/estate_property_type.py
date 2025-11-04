# file: /home/$USER/src/tutorials/estate/models/estate_property_type.py

from odoo import models, fields

class EstatePropertyType(models.Model):
    _name = 'estate.property.type'
    _description = 'Property Type'

    name = fields.Char(string='Property Type', required=True)
