# Copyright 2019 Tecnativa - Pedro M. Baeza
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Employee Calendar Planning",
    'summary': "Links employees to working calendars.",
    'description': '''
Employee Calendar Planning
==========================

    Links employees to working calendars.

    Features:

        - UI Integration: Extends 2 view(s) in the Odoo interface.
        - Extends Odoo: Builds on employee_id, hr.employee, hr.employee.calendar, resource.calendar.
    ''',
    "version": "18.0.1.0.1",
    "category": "Human Resources",
    "website": "https://vertel.se/apps/odoo-oca-hr/hr_employee_calendar_planning",
    "author": "Tecnativa,Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "depends": ["hr"],
    "data": [
        "security/ir.model.access.csv",
        "views/hr_employee_views.xml",
        "views/resource_calendar_views.xml",
    ],
    "post_init_hook": "post_init_hook",
    "maintainers": ["victoralmau", "pedrobaeza"],
}
