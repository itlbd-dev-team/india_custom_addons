# -*- coding: utf-8 -*-
{
    'name': "ITL HRMS Module",
    'summary': "Updated all types of HR Customizations",
    'description': "Custmize Employeee, Leave, Attendance and others",
    'author': "ITL Bangladesh Private Limited",
    'website': "https://itl-group.com",
    'category': 'HR Module',
    'version': '16.0.0.1',
    'price': 0,
    'currency': 'USD',
    'license': 'OPL-1',
    'depends': ['base', 'hr'],
    'data': [
        'security/ir.model.access.csv',
        # 'views/controller.xml',
        # 'inherit_view/controller.xml',
        # 'inherit_view/inherit_employee_form_view.xml',
        'inherit_view/inherit_employee_form_view.xml',
        'inherit_view/_inherit_bank_form_view.xml',

    ],
    'assets': {
        'web.assets_backend': [
            'itl_hrms_module/static/src/scss/employee.scss',
        ],
    },

    "qweb": [
        'static/src/xml/*.xml',
    ],

    'images': [
        'static/description/parking.png',
    ],
}
