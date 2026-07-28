# -*- coding: utf-8 -*-
{
    'name': 'Meter Reading Billing (Water/Electricity)',
    'version': '19.0.1.0.0',
    'category': 'Accounting/Accounting',
    'summary': 'Adds Previous / New / Actual meter reading columns to customer invoices and auto-fills Quantity from Actual reading.',
    'description': """
Meter Reading Billing
=====================
Custom module built for utility providers to streamline billing based on physical meter inputs.

What it does:
------------
* Adds a 'Metered Product' toggle to product templates.
* Expands customer invoice lines with Previous, New, and Actual Reading fields.
* Auto-calculates consumed units and sets the invoice quantity automatically.
* Updates invoice form views and standard printouts.
""",
    'author': 'Wycliff Mutua',
    'website': 'https://github.com/wycliffmutua',
    'license': 'LGPL-3',
    'depends': ['account'],
    'data': [
        'views/product_template_views.xml',
        'views/account_move_views.xml',
        'report/invoice_report_templates.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
