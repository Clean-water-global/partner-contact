# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

from odoo.tests import tagged

from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged("post_install", "-at_install")
class TestInvoiceCompanyGroup(AccountTestInvoicingCommon):
    def test_group_by_and_filter(self):
        group = self.env["res.partner"].create(
            {"name": "Invoice group", "is_company": True}
        )
        self.partner_a.company_group_id = group
        grouped = self._create_invoice(
            partner_id=self.partner_a,
            invoice_line_ids=[
                self._prepare_invoice_line(product_id=self.product_a, price_unit=40),
                self._prepare_invoice_line(product_id=self.product_b, price_unit=7),
            ],
        )
        ungrouped = self._create_invoice(
            partner_id=self.partner_b,
            invoice_line_ids=[
                self._prepare_invoice_line(product_id=self.product_a, price_unit=10)
            ],
        )
        report = self.env["account.invoice.report"]
        domain = [("move_id", "in", (grouped | ungrouped).ids)]
        rows = report._read_group(
            domain, ["company_group_id"], ["__count", "price_subtotal:sum"]
        )
        self.assertEqual(
            {partner.id: (count, subtotal) for partner, count, subtotal in rows},
            {group.id: (2, 47), False: (1, 10)},
        )
        lines = report.search(domain + [("company_group_id", "=", group.id)])
        self.assertEqual(lines.move_id, grouped)
        self.assertEqual(lines.company_group_id, group)

    def test_partner_group_change(self):
        invoice = self._create_invoice(partner_id=self.partner_a)
        report = self.env["account.invoice.report"]
        domain = [("move_id", "=", invoice.id)]
        self.assertFalse(report.search(domain).company_group_id)
        self.partner_a.company_group_id = self.partner_b
        report.invalidate_model()
        self.assertEqual(report.search(domain).company_group_id, self.partner_b)
