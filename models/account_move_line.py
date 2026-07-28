# -*- coding: utf-8 -*-
from odoo import api, fields, models


class AccountMoveLine(models.Model):
    """Extend invoice lines with meter reading columns: Previous, New, Actual."""
    _inherit = 'account.move.line'

    x_is_metered = fields.Boolean(
        related='product_id.x_is_metered_product',
        string='Is Metered',
        store=True,
        help='Technical field used to show/hide the meter reading columns.',
    )

    x_meter_previous = fields.Float(
        string='Previous',
        compute='_compute_x_meter_previous',
        store=True,
        readonly=True,
        digits='Product Unit of Measure',
        help='Previous meter reading, automatically pulled from this customer\'s '
             'last posted invoice for the same product.',
    )

    x_meter_new = fields.Float(
        string='New',
        store=True,
        digits='Product Unit of Measure',
        help='New meter reading captured for this billing period.',
    )

    x_meter_actual = fields.Float(
        string='Actual',
        compute='_compute_x_meter_actual',
        store=True,
        readonly=True,
        digits='Product Unit of Measure',
        help='Consumption for this period: New minus Previous.',
    )

    @api.depends('product_id', 'move_id.partner_id', 'move_id.invoice_date', 'move_id.state')
    def _compute_x_meter_previous(self):
        for line in self:
            previous_reading = 0.0
            if line.x_is_metered and line.product_id and line.move_id.partner_id:
                domain = [
                    ('move_id.partner_id', '=', line.move_id.partner_id.id),
                    ('move_id.move_type', '=', 'out_invoice'),
                    ('move_id.state', '=', 'posted'),
                    ('product_id', '=', line.product_id.id),
                    ('id', '!=', line._origin.id),
                ]
                if line.move_id.invoice_date:
                    domain.append(('move_id.invoice_date', '<', line.move_id.invoice_date))
                previous_line = self.env['account.move.line'].search(
                    domain, order='move_id.invoice_date desc, id desc', limit=1
                )
                previous_reading = previous_line.x_meter_new if previous_line else 0.0
            line.x_meter_previous = previous_reading

    @api.depends('x_meter_new', 'x_meter_previous')
    def _compute_x_meter_actual(self):
        for line in self:
            line.x_meter_actual = line.x_meter_new - line.x_meter_previous if line.x_is_metered else 0.0
            
    @api.onchange('x_meter_new', 'x_meter_previous', 'product_id')
    def _onchange_x_meter_reading(self):
        for line in self:
            if line.x_is_metered:
                line.quantity = line.x_meter_actual

    def _sync_quantity_from_meter(self):
        for line in self:
            if line.x_is_metered:
                target_qty = line.x_meter_new - line.x_meter_previous
                if line.quantity != target_qty:
                    line.with_context(x_skip_meter_sync=True).quantity = target_qty

    @api.model_create_multi
    def create(self, vals_list):
        lines = super().create(vals_list)
        lines.filtered('x_is_metered')._sync_quantity_from_meter()
        return lines

    def write(self, vals):
        result = super().write(vals)
        if not self.env.context.get('x_skip_meter_sync') and (
            'x_meter_new' in vals or 'product_id' in vals
        ):
            self.filtered('x_is_metered')._sync_quantity_from_meter()
        return result