from odoo import fields, models, api, exceptions
from odoo.exceptions import UserError
from datetime import datetime
from odoo.models import Model


class InheritBankInfo(models.Model):
    _inherit = 'res.bank'


    swift_bank_code = fields.Char(string="SWIFT Code")
    bank_bin_no = fields.Char(string="BIN No")
    bank_tin_no = fields.Char(string="TIN No.")
    issuing_branch = fields.Many2one('branch.info', string="Issuing Branch", index=True)
    routing_no = fields.Char(string="Routing No.")

    # bank_address_ids = fields.Many2many(
    #     'bank.address',
    #     'res_bank_bank_address_rel',
    #     'res_bank_id',
    #     'address_id',
    #     string='Bank Addresses',
    # )