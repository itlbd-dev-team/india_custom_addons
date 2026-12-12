# -*- coding: utf-8 -*-
{
    'name': "ITL HRMS Module",
    'summary': "Updated all types of HR Customizations",
    'description': "Customize Employee, Leave, Attendance and others",
    'author': "ITL Bangladesh Private Limited",
    'website': "https://itl-group.com",
    'category': 'Human Resources',
    'version': '16.0.0.2',
    'license': 'OPL-1',
    'depends': ['base', 'hr'],
    'data': [
        'security/ir.model.access.csv',
        'inherit_view/inherit_employee_form_view.xml',
        'inherit_view/_inherit_bank_form_view.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'itl_hrms_module/static/src/scss/employee.scss',
        ],
    },
    'installable': True,
    'application': False,
}
