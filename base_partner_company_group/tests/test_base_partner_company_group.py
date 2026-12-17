# Copyright 2020 Ecosoft Co., Ltd (http://ecosoft.co.th/)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo.addons.base.tests.common import BaseCommon


class TestBasePartnerCompanyGroup(BaseCommon):
    _test_user_groups = ("base.group_user", "base.group_partner_manager")

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner_model = cls.env["res.partner"]
        cls.company = cls.partner_model.create(
            {"name": "Test Company", "vat": "FR40303265045", "is_company": True}
        )
        cls.contact = cls.partner_model.create(
            {"name": "Test Contact", "type": "contact", "parent_id": cls.company.id}
        )

    def test_base_partner_company_group(self):
        self.company.write({"company_group_id": self.company.id})
        self.assertEqual(self.company.company_group_id, self.contact.company_group_id)

    def test_group_action_is_not_the_default_contact_route(self):
        # The web router selects the first window action in name order for
        # a bare res.partner link. The members list requires active_ids.
        action = self.env.ref("base_partner_company_group.action_open_group_members")
        default = self.env["ir.actions.act_window"].sudo().search(
            [("res_model", "=", "res.partner")], limit=1
        )
        self.assertNotEqual(default, action)
        self.assertIn("form", default.view_mode.split(","))
        self.company.company_group_id = self.company
        members = self.company.action_view_company_group_members()
        self.assertEqual(members["id"], action.id)
        self.assertIn(self.company, self.partner_model.search(members["domain"]))
