# -*- coding: utf-8 -*-
#####

{
    'name': 'Odoo Title and Favicon',
    'version': '16.0.0',
    'sequence': 1,
    'summary': """
        This module customizes title and favicon logo, boosting brand recognition and success.
    """,
    'description': "Custom Title & Favicon",
    'author': 'Md. Aminul Islam',
    'maintainer': 'Md. Aminul Islam',
    'price': '0.0',
    'currency': 'USD',
    'website': '',
    'license': 'LGPL-3',
    'images': [
        'static/description/banner.png'
    ],
    'depends': [
        'web'
    ],
    'data': [
        'data/demo_data.xml',
        'views/favicon.xml',
    ],
    'assets': {
        'web.assets_backend_prod_only': [
            'custom_title_and_favicon/static/src/js/favicon.js',
        ],
    },
    'demo': [

    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'qweb': [
        
    ],
}
