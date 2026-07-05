from datetime import datetime

from odoo import fields, models, api
from odoo.exceptions import ValidationError


class ComputerBrandName(models.Model):
    _name = 'brand.info'
    _rec_name = 'name'

    name = fields.Char(string="Brand Name.")
    brand_id = fields.Integer(string="Brand ID")
    parent_id = fields.Many2one('brand.info', string="Parent Name(Brand)",index=True)

    company_id = fields.Many2one('res.company', string='Company', index=True, default=lambda self: self.env.company)

