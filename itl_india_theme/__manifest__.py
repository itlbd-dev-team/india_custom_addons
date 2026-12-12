# -*- coding: utf-8 -*-
{
    'name': 'ITL India Theme',
    'version': '16.0.4.7.0',
    'category': 'Themes/Backend',
    'summary': 'ITL backend theme: start-button app sidebar, branded login page, '
               'list/form/kanban hover effects',
    'description': """
ITL India Theme
===============
* Start-button sidebar (same as custom_login_page): Odoo's default apps
  button opens a slide-out drawer listing the apps, with a search box;
  click an app to open it, click the button again / backdrop / x / Esc to
  close. The top-bar section menus stay as in standard Odoo.
* Chatter (log/messages) hidden when a form opens: "Show Chatter" button
  shows it, "Hide" in the chatter bar hides it again
* Buttons in the ITL orange (#e18c49), same as custom_login_page
* ITL split-screen login / reset-password / sign-up page (same design as
  custom_login_page), with an optional per-company background image
  (Settings > Companies > Login Background)
* ITL navy colours on the navbar, buttons, search, list and form views
* Hover effects on buttons, dropdowns, list rows, sortable headers, group
  rows, stat buttons, kanban cards and settings boxes
* Form sheets with rounded cards, accented separators and tabs
""",
    'author': 'ITL Bangladesh',
    'website': 'https://itl-group.com',
    'license': 'LGPL-3',
    'depends': ['web', 'mail'],
    'data': [
        'views/res_company_views.xml',
        'views/web_login.xml',
        'views/web_layout.xml',
        'data/favicon_data.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'itl_india_theme/static/src/scss/sidebar_theme.scss',
            'itl_india_theme/static/src/scss/itl_colors.scss',
            'itl_india_theme/static/src/scss/backend_ui.scss',
            'itl_india_theme/static/src/scss/itl_buttons.scss',
            'itl_india_theme/static/src/js/navbar_patch.js',
            'itl_india_theme/static/src/xml/navbar.xml',
            'itl_india_theme/static/src/chatter/chatter_toggle.js',
            'itl_india_theme/static/src/chatter/chatter_toggle.xml',
            'itl_india_theme/static/src/chatter/chatter_toggle.scss',
        ],
        'web.assets_frontend': [
            'itl_india_theme/static/src/scss/login.scss',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
}
