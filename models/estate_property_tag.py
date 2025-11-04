# file: /home/$USER/src/tutorials/estate/models/estate_property_tag.py

from odoo import models, fields

class EstatePropertyTag(models.Model):
    _name = 'estate.property.tag'
    _description = 'Property Tag'

    name = fields.Char(string='Tag Name', required=True)
