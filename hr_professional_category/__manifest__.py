# Copyright 2021 César Fernández Domínguez
# Copyright 2024 Tecnativa - Víctor Martínez
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "HR Professional Category",
    'summary': "Adds professional categories to employees.",
    'description': '''
HR Professional Category
========================

    Adds professional categories to employees.

    Features:

        - UI Integration: Extends 2 view(s) in the Odoo interface.
        - Extends Odoo: Builds on hr.contract, hr.professional.category.
    ''',
    "version": "18.0.1.0.0",
    "category": "Human Resources",
    "website": "https://vertel.se/apps/odoo-oca-hr/hr_professional_category",
    "author": "Tecnativa, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "depends": ["hr_contract"],
    "installable": True,
    "data": [
        "security/ir.model.access.csv",
        "security/security.xml",
        "views/hr_professional_category_views.xml",
        "views/hr_contract_views.xml",
    ],
    "demo": ["demo/hr_professional_category_demo.xml"],
    "maintainers": ["victoralmau"],
}
