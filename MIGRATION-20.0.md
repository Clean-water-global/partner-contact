# Odoo 20.0 ports

This maintenance branch is based on [OCA/partner-contact at 9c28e783d](https://github.com/OCA/partner-contact/tree/9c28e783d89df338a063c55b45d8f22eb5ae2de4).
The original copyright notices and module licenses apply.

The upstream branch includes `partner_firstname` and
`partner_contact_access_link`. The latter stays unchanged. This fork of
`partner_firstname` (20.0.1.0.1) depends on Mail so Odoo can initialize
its contact parser before the stricter split-name constraints apply.
It preserves batched contact imports and their order, including per-record
name defaults. Copying a user with explicit first or last names keeps those
names on the related contact. Use a fresh database to test installation
order as well as a module update to exercise existing contacts.

The following modules add external map navigation, partner relations and
company groups.

For upgrades from 18.0, install Odoo's upgrade utilities first. The relation
migration renames both sides of the relation type and category fields and
lets the module rebuild its SQL views. Review the relation counts and both
directions of linked partners after updating. Company groups cover contacts,
sale orders, invoices and CRM leads.

The contextual members action follows the ordinary Contacts and Customers
actions in English name order so a direct contact link opens a form.
Invoice Analysis extends `_select_list` with the move's stored company group.
Check filtering, grouping and totals with both grouped and ungrouped partners.
The group on a draft invoice should follow a change on the contact.


## Source revisions

| Module | Original source | Version in this fork |
| --- | --- | --- |
| `account_partner_company_group` | [OCA/partner-contact at f581d8c0d](https://github.com/OCA/partner-contact/tree/f581d8c0d9f1ef7284c80a7dfd4548c2412a0731/account_partner_company_group) | 20.0.1.0.1 |
| `base_partner_company_group` | [OCA/partner-contact at f581d8c0d](https://github.com/OCA/partner-contact/tree/f581d8c0d9f1ef7284c80a7dfd4548c2412a0731/base_partner_company_group) | 20.0.1.1.0 |
| `crm_partner_company_group` | [OCA/partner-contact at f581d8c0d](https://github.com/OCA/partner-contact/tree/f581d8c0d9f1ef7284c80a7dfd4548c2412a0731/crm_partner_company_group) | 20.0.1.0.0 |
| `partner_company_group` | [OCA/partner-contact at f581d8c0d](https://github.com/OCA/partner-contact/tree/f581d8c0d9f1ef7284c80a7dfd4548c2412a0731/partner_company_group) | 20.0.1.0.0 |
| `partner_external_map` | [OCA/partner-contact at 4f99e48b0](https://github.com/OCA/partner-contact/tree/4f99e48b05251d4b1db36dd191bb09d6e1f0ae6f/partner_external_map) | 20.0.1.0.0 |
| `partner_multi_relation` | [OCA/partner-contact at f581d8c0d](https://github.com/OCA/partner-contact/tree/f581d8c0d9f1ef7284c80a7dfd4548c2412a0731/partner_multi_relation) | 20.0.1.0.0 |
| `sale_partner_company_group` | [OCA/partner-contact at f581d8c0d](https://github.com/OCA/partner-contact/tree/f581d8c0d9f1ef7284c80a7dfd4548c2412a0731/sale_partner_company_group) | 20.0.1.0.0 |

## Verification

Use a disposable Odoo 20 database with demo records and the required repositories on the add-ons path. Run the module tests after installation.

```sh
odoo-bin -d oca_test --with-demo -i partner_multi_relation,partner_external_map,account_partner_company_group,base_partner_company_group,crm_partner_company_group,partner_company_group,sale_partner_company_group \
  --test-tags=/partner_multi_relation,/partner_external_map,/account_partner_company_group,/base_partner_company_group,/crm_partner_company_group,/partner_company_group,/sale_partner_company_group --stop-after-init
```
