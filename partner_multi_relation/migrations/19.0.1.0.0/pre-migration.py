# Copyright 2025 Therp BV <http://therp.nl>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).
from odoo.upgrade import util


def migrate(cr, version):
    """Move the 18.0 relation fields before Odoo initializes the new names."""
    if not version:
        return
    cr.execute("DROP VIEW IF EXISTS res_partner_relation_all")
    cr.execute("DROP VIEW IF EXISTS res_partner_relation_type_selection")
    for old, new in (
        ("contact_type_left", "left_partner_type"),
        ("contact_type_right", "right_partner_type"),
        ("partner_category_left", "left_partner_category_id"),
        ("partner_category_right", "right_partner_category_id"),
    ):
        if util.column_exists(cr, "res_partner_relation_type", old):
            util.rename_field(cr, "res.partner.relation.type", old, new)
