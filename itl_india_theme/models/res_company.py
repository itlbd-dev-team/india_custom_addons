# -*- coding: utf-8 -*-
import base64

from odoo import api, fields, models, tools


class ResCompany(models.Model):
    _inherit = 'res.company'

    # Own field name, so it never clashes with custom_login_page's bg_image
    # if both modules end up installed in the same database.
    itl_login_background = fields.Binary(
        string='Login Background',
        attachment=True,
        help='Image shown behind the brand panel of the login page. '
             'Leave empty to use the plain ITL gradient.',
    )

    # ------------------------------------------------------------------
    # Browser tab icon (favicon): always the ITL logo
    # ------------------------------------------------------------------
    @api.model
    def _itl_favicon_b64(self):
        with tools.file_open('itl_india_theme/static/src/img/itl_favicon.png', 'rb') as f:
            return base64.b64encode(f.read())

    def _get_default_favicon(self, original=False):
        # used by res.company.create(): new companies get the ITL icon too
        return self._itl_favicon_b64()

    @api.model
    def _itl_apply_favicon(self):
        """Called from data/favicon_data.xml on every install / upgrade."""
        self.sudo().with_context(active_test=False).search([]).write(
            {'favicon': self._itl_favicon_b64()})
