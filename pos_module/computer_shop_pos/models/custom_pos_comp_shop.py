from datetime import datetime

from odoo import fields, models, api
from odoo.exceptions import ValidationError


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    comp_brand_name = fields.Many2one(comodel_name='brand.info', string="Brand Name.")
    model_no = fields.Char(string="Model No.")
    computer_generation = fields.Selection(
        [('1', 'First Generation'),
         ('2', 'Second Generation'),
         ('3', 'Third Generation'),
         ('4', '4Th Generation'),
         ('5', '5Th Generation'),
         ('6', 'Six Generation'),
         ('7', 'Seven Generation'),
         ('8', 'Eight Generation'),
         ('9', 'Nine Generation'),
         ('10', 'Ten Generation'),
         ('11', '11Th Generation'),
         ('12', '12Th Generation'),
         ('13', '13Th Generation'),
         ('14', '14Th Generation'),
         ('15', '15Th Generation')],
        string='Generation'
    )
    processor = fields.Selection(
        [('i3', 'Core i-3'),
         ('i5', 'Core i-5'),
         ('i7', 'Core i-7'),
         ('i9', 'Core i-9'),
         ('i11', 'Core i-11'),
         ('i13', 'Core i-13')],
        string='Processor'
    )
    comp_ram = fields.Char(string="RAM.")
    ssd = fields.Char(string="SSD.")
    warranty = fields.Char(string="Warranty", default="Five Years Service Warranty")
    guarantee = fields.Char(string="Guarantee", default="15 Days replace Guarantee")

