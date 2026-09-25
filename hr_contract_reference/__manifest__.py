# copyright 2011,2013 Michael Telahun Makonnen <mmakonnen@gmail.com>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).
{
    "name": "HR Contract Reference",
    'summary': "Adds a reference field to contracts.",
    'description': '''
HR Contract Reference
=====================

    Adds a reference field to contracts.

    Features:

        - Extends Odoo: Builds on hr.contract.
    ''',
    "version": "18.0.1.0.0",
    "category": "Generic Modules/Human Resources",
    "author": "Michael Telahun Makonnen, "
    "Fekete Mihai (Forest and Biomass Services Romania), "
    "Odoo Community Association (OCA)",
    "website": "https://vertel.se/apps/odoo-oca-hr/hr_contract_reference",
    "license": "AGPL-3",
    "depends": ["hr_contract"],
    "data": ["data/hr_contract_sequence.xml"],
    "installable": True,
}
