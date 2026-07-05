# -*- coding: utf-8 -*-
#################################################################################
#
#   Copyright (c) 2016-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
#################################################################################

from odoo import api, fields, models, tools, _
from odoo.tools import float_is_zero
from collections import defaultdict
from odoo.exceptions import UserError
import logging
_logger = logging.getLogger(__name__)


class InheritPosSession(models.Model):
    _inherit = "pos.session"
    
    
    def _loader_params_res_partner(self):
        result = super()._loader_params_res_partner()
        result['search_params']['fields'].extend(['property_payment_term_id','prevent_partial_payment'])
        return result
            