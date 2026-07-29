# Meter Reading Billing (Water/Electricity) — Odoo Custom Module

## Purpose
Extends Odoo's Accounting/Invoicing module so utility companies (water, electricity, etc.) can bill customers directly from meter readings instead of typing quantities by hand. 

Adds **Previous**, **New**, and **Actual** columns to customer invoice lines, auto-calculates consumption (`Actual = New - Previous`), and auto-syncs **Quantity** to **Actual** so invoice totals calculate automatically.

* **Previous:** Read-only float field. Auto-fetched from the customer's last posted invoice for the same product. Defaults to `0.00` if none exists.
* **New:** Editable float field. The meter reading entered for the current billing cycle.
* **Actual:** Read-only float field. Computed automatically as `New - Previous`.
* **Quantity:** Read-only float field. Auto-synced to **Actual** on metered products to keep line pricing accurate.

*Note: Only products flagged as **"Metered Product"** trigger this behavior. Standard products on the same invoice operate normally.*

## Module Structure

The module follows Odoo's standard layout and is organized as follows:

* `__init__.py` and `__manifest__.py` — Root module definition and manifest configurations.
* `models/`
  * `product_template.py` — Extends product templates with the 'is_metered' toggle.
  * `account_move_line.py` — Handles previous/new/actual reading computations and quantity syncing.
* `views/`
  * `product_template_views.xml` — Adds the metered product checkbox to the product form view.
  * `account_move_views.xml` — Integrates reading columns into customer invoice lines.
* `report/`
  * `invoice_report_templates.xml` — Updates the QWeb PDF template to display meter columns.
* `README.md` — Setup, testing, and implementation details.

## Dependencies
- **Odoo 19.0** (Community or Enterprise).
- Depends only on the standard **`account`** module—no third-party Python packages required.

## Installation
1. Copy the `water_meter_billing` directory into your Odoo `addons_path` (e.g., `custom_modules/`).
2. Restart your Odoo server so it detects the new module directory.
3. Log into Odoo, enable **Developer Mode**, go to **Apps**, click **Update Apps List**, search **"Meter Reading Billing"**, and click **Install**.

## How to Test
1. **Configure Product:** Go to **Invoicing → Customers → Products**, open a product (e.g., "Water Meter Supply"), check **Metered Product**, and save.
2. **First Invoice:** Create an invoice for Customer A with that product. Enter `120` under **New**. Confirm **Actual** and **Quantity** auto-fill to `120`. Click **Confirm/Post**.
3. **Second Invoice:** Create a new invoice for Customer A with the same product. Confirm **Previous** auto-fills with `120`. Enter `175` under **New**—confirm **Actual** and **Quantity** both update to `55`.
4. **PDF Report:** Click **Print → Invoices** and verify that Previous, New, and Actual columns appear on the printed invoice.
5. **Standard Product Check:** Add a non-metered product to an invoice and verify that its Quantity remains manually editable without meter inputs.