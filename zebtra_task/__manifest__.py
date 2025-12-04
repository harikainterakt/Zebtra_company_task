{
    'name': "BANK KYC APPLICATION",
    'version': '1.0',
    'summary': "KYC Application Form for Bank Users",
    'description': "This module manages digital KYC and account application with PAN/Aadhaar, video KYC, photo upload, nominee, etc.",
    'author': "Harika",
    'category': 'Custom',
    'depends': ['base','website','web'],
    'data': [
        'security/ir.model.access.csv',
        'views/bank_application_form_views.xml',
        'views/bank_application_form_website_views.xml'
        # 'views/bank_form_website_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            # 'b_a/static/src/js/live_photo_capture.js',
        ],
    },
    'images': ['static/description/icon.png'],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
