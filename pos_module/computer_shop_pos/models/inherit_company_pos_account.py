from datetime import datetime

from odoo import fields, models, api
from odoo.exceptions import ValidationError


class ResCompany(models.Model):
    _inherit = 'res.company'

    # account_default_pos_receivable_account_id = fields.Many2one(string="Default PoS Receivable Account")

