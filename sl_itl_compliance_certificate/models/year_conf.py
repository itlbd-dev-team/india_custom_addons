from odoo import fields, models, api, _
from odoo.exceptions import UserError
from datetime import date, timedelta
import logging

_logger = logging.getLogger(__name__)


class YearConfigure(models.Model):
    _name = 'year.conf'
    _description = 'Year Configuration'
    _rec_name = 'name'

    name = fields.Char(
        string='Year',
        required=True,
    )
    # date = fields.Date(string='Date', default=date.today)


