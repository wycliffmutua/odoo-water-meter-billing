# -*- coding: utf-8 -*-
from odoo import fields, models


class ProductTemplate(models.Model):
    """Extend Product so it can be flagged as 'metered' (billed by meter reading)."""
    _inherit = 'product.template'

    x_is_metered_product = fields.Boolean(
        string='Metered Product',
        help='Enable this for products billed by meter reading (e.g. Water Supply, '
             'Electricity Units). When enabled, invoice lines for this product will show '
             'the Previous / New / Actual reading columns, and Quantity will be '
             'auto-calculated as (New - Previous).',
    )