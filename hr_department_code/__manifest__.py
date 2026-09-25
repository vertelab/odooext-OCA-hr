# Copyright 2021 Ecosoft Co., Ltd. (http://ecosoft.co.th)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    "name": "HR department code",
    'summary': "Adds codes to departments.",
    'description': '''
HR department code
==================

    Adds codes to departments.

    Features:

        - UI Integration: Extends 1 view(s) in the Odoo interface.
        - Extends Odoo: Builds on hr.department.
    ''',
    "version": "18.0.1.0.0",
    "license": "AGPL-3",
    "category": "Human Resources",
    "author": "Ecosoft, Odoo Community Association (OCA)",
    "website": "https://vertel.se/apps/odoo-oca-hr/hr_department_code",
    "depends": ["hr"],
    "data": ["views/hr_department_views.xml"],
    "installable": True,
    "maintainer": ["Saran440"],
}
