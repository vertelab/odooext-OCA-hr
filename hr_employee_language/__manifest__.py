# Copyright (C) 2017-Today: Odoo Community Association (OCA)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).
{
    "name": "HR Employee Language",
    'summary': "Adds language skills to employees.",
    'description': '''
HR Employee Language
====================

    Adds language skills to employees.

    Features:

        - UI Integration: Extends 2 view(s) in the Odoo interface.
        - Extends Odoo: Builds on hr.employee, hr.employee.language.
    ''',
    "version": "18.0.1.0.0",
    "category": "Human Resources",
    "license": "AGPL-3",
    "author": "Savoir-faire Linux, Acsone, Odoo Community Association (OCA)",
    "website": "https://vertel.se/apps/odoo-oca-hr/hr_employee_language",
    "depends": ["hr"],
    "data": [
        "security/ir.model.access.csv",
        "views/hr_employee.xml",
        "views/hr_employee_language.xml",
    ],
    "installable": True,
}
