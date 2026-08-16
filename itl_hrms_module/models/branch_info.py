
from odoo import fields, models, api
from odoo.exceptions import UserError


class BranchInfo(models.Model):
    _name = 'branch.info'
    _description = 'Branch Information'
    _rec_name = 'name'


    name = fields.Char(string="Branch Name")




