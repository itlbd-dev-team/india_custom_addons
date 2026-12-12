# -*- coding: utf-8 -*-
################################################################################
#
# ITLBD Solutions
################################################################################

{
    'name': "India ITl Compliance & Certificate Module",
    'version': '16.0.1.11',
    'live_test_url': '',
    'summary': """This module assists in Tracking and mail notification for certificate expiry date""",
    'description': """ Module helps to Certificate Issue track and also update the notifincation to the users """,
    'license': 'LGPL-3',
    'website': "https://labelvantage.itl-group.com/cgi-bin/wspd_cgi.sh/WService=lvlive/itl001.htm",
    'author': 'ITLBD Private Limited',
    'category': 'Tools',
    'depends': ['base', 'portal', 'web'],
    # 'depends': ['base', 'portal'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/certificate_tracker_form_view.xml',
        'views/reminder_info.xml',
        'data/certification_expiry_mail_template.xml',
        'data/auto_mail_send_process.xml',

    ],
    'assets': {
        'web.assets_backend': [
            'india_compliance_certificate/static/src/scss/certificate_form.scss',
        ],
    },
    'images': ['static/description/banner.png'],
    'sequence': 1,
    "application": True,
    "installable": True
}
