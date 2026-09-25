# Copyright 2018 Brainbean Apps (https://brainbeanapps.com)
# Copyright 2020 CorporateHub (https://corporatehub.eu)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

{
    "name": "HR Employee Service from Contracts",
    'summary': "Links employees to service contracts.",
    'description': '''
HR Employee Service from Contracts
==================================

    Employee service information & duration based on employee's contracts.

    Features:

        - Extends Odoo: Builds on hr.employee.
    ''',
    "version": "18.0.1.0.0",
    "category": "Human Resources",
    "website": "https://vertel.se/apps/odoo-oca-hr/hr_employee_service_contract",
    "author": "CorporateHub, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "summary": (
        "Employee service information & duration based on employee's contracts"
    ),
    "depends": ["hr", "hr_contract", "hr_employee_service"],
}
