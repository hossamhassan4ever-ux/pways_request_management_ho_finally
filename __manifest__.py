# -*- coding: utf-8 -*-
{
    'name': "HR Request / Service Management",
    'summary': """Employee can request for laptop, leave, expense, loan, advance salary, incident or accident.
Employee Request management
Employee service management
Leave request portal
Employee Expense 
Employee loan 
Employee advance salary portal
Employee portal management""",
    'category': 'Generic Modules/Human Resources',
    'author':'Preciseways',
    'website': "http://www.preciseways.com",
    'version': '18.0.1.0.0',
    'depends': ['hr_holidays','hr_expense'],
    'data': [
        'security/ir.model.access.csv',
        'security/security.xml',
        'data/data.xml',
        'wizard/leave_wizard_views.xml',
        'wizard/expense_wizard_view.xml',
        'wizard/journal_entry.xml',
        'views/hr_request.xml',
        'views/inherited_view.xml',
        'views/hr_loan.xml',
        'views/hr_accident.xml'
    ],
    'installable' : True,
    'auto_install': False,
    'application' :  True,
    'price': 31.0,
    'currency': 'EUR',
    'images':['static/description/banner.png'],
    'license': 'OPL-1'
}
