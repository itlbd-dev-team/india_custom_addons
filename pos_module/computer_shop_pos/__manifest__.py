# -*- coding: utf-8 -*-
{
    'name': "Pos Computer Shop",
    'summary': "This module is for the customisation of pos module of the computer shop",
    'description': "Barakah Pos computer shop",
    'sequence': '-906',
    'author': "By: soft. Eng. Md. Aminul Islam",
    'version': '0.16',
    'depends': ['hr'],
    'assets': {'web.asset_fronted': ['computer_shop_pos/static/src/css/custom.css', ], },
    'license': 'AGPL-3',
    'data': [
        'security/ir.model.access.csv',
        # 'security/itl_security.xml',
        'views/brand_name_view.xml',
        'views/res_config_company_views.xml',
        'views/custom_pos_comp_shop_view.xml',

    ],
    'installable': True,
    'auto_install': False
}
