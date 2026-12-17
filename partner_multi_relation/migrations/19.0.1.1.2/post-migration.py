# Copyright 2026 Vauxoo <https://www.vauxoo.com>.
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).


def migrate(cr, version):
    """Detach stale menu references to the retired relation SQL view."""
    if not version:
        return
    cr.execute(
        """
        UPDATE ir_ui_menu AS menu
           SET action = NULL
          FROM ir_model_data AS data
         WHERE data.model = 'ir.ui.menu'
           AND data.res_id = menu.id
           AND data.module = 'partner_multi_relation'
           AND menu.action LIKE 'ir.actions.act_window,%'
           AND NOT EXISTS (
               SELECT 1
                 FROM ir_act_window AS action
                WHERE action.id = split_part(menu.action, ',', 2)::integer
           )
        """,
    )
