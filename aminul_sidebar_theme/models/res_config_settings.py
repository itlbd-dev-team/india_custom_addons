# -*- coding: utf-8 -*-
from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    sidebar_theme_dark_mode = fields.Boolean(
        string='Dark Sidebar',
        config_parameter='aminul_sidebar_theme.dark_mode',
        help='Use a dark background for the left sidebar menu.',
    )
    sidebar_theme_default_collapsed = fields.Boolean(
        string='Start Collapsed',
        config_parameter='aminul_sidebar_theme.default_collapsed',
        help='Sidebar opens in icon-only (collapsed) mode by default '
             'for new sessions.',
    )
