# -*- coding: utf-8 -*-
{
    'name': 'Aminul Sidebar Backend Theme',
    'version': '16.0.1.0.0',
    'category': 'Themes/Backend',
    'summary': 'Vertical, collapsible sidebar navigation for the Odoo backend',
    'description': """
Aminul Sidebar Backend Theme
=============================
Replaces the default horizontal top-menu navigation with a clickable,
collapsible left sidebar - similar in spirit to popular sidebar backend
themes.

Features
--------
* Left sidebar listing all apps and their menus/sub-menus as a clickable tree
* Collapse / expand toggle (remembers state via localStorage)
* Flyout submenus when the sidebar is collapsed to icon-only mode
* Active app / active menu highlighting
* Scrollable sidebar independent from the main content area
* Light / Dark sidebar switch from Settings > General Settings
* No JS framework dependency beyond Odoo's own OWL - pure patch, no core
  file overrides, safe to install/uninstall/upgrade alongside other apps
""",
    'author': 'Aminul',
    'website': '',
    'license': 'LGPL-3',
    'depends': ['web', 'base_setup'],
    'data': [
        'views/res_config_settings_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'aminul_sidebar_theme/static/src/scss/sidebar_theme.scss',
            'aminul_sidebar_theme/static/src/scss/itl_colors.scss',
            'aminul_sidebar_theme/static/src/js/sidebar.js',
            'aminul_sidebar_theme/static/src/xml/sidebar.xml',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
}
