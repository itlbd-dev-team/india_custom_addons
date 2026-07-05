# -*- coding: utf-8 -*-
#################################################################################
#
#   Copyright (c) 2016-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>)
#   See LICENSE file for full copyright and licensing details.
#   License URL : <https://store.webkul.com/license.html/>
#
#################################################################################

from odoo import api, fields, models, tools, _
from odoo.tools import float_is_zero
from odoo.exceptions import UserError
from odoo.osv.expression import AND
import logging
_logger = logging.getLogger(__name__)


class PosOrder(models.Model):
    _inherit = "pos.order"

    invoice_remark = fields.Char(string="Invoice Remark")
    is_partially_paid = fields.Boolean(string="Is Partially Paid")
    wk_order_amount = fields.Float(string="Order Total")
    amount_due = fields.Float(
        string="Due Amount", compute="_compute_payment_status", compute_sudo=True)
    payment_status = fields.Selection(string="Payment Status", selection=[
        ('unpaid', 'Unpaid'),
        ('paid', 'Paid'),
        ('partially_paid', 'Partially Paid'),
    ], compute="_compute_payment_status", compute_sudo=True, store=True)
#-- start custom
    comp_brand_name = fields.Many2one(comodel_name='brand.info', string="Brand Name.")
    model_no = fields.Char(string="Model No.")
    computer_generation = fields.Selection(
        [('1', 'First Generation'),
         ('2', 'Second Generation'),
         ('3', 'Third Generation'),
         ('4', '4Th Generation'),
         ('5', '5Th Generation'),
         ('6', 'Six Generation'),
         ('7', 'Seven Generation'),
         ('8', 'Eight Generation'),
         ('9', 'Nine Generation'),
         ('10', 'Ten Generation'),
         ('11', '11Th Generation'),
         ('12', '12Th Generation'),
         ('13', '13Th Generation'),
         ('14', '14Th Generation'),
         ('15', '15Th Generation')],
        string='Generation'
    )
    processor = fields.Selection(
        [('i3', 'Core i-3'),
         ('i5', 'Core i-5'),
         ('i7', 'Core i-7'),
         ('i9', 'Core i-9'),
         ('i11', 'Core i-11'),
         ('i13', 'Core i-13')],
        string='Processor'
    )
    comp_ram = fields.Char(string="RAM.")
    ssd = fields.Char(string="SSD.")
    warranty = fields.Char(string="Warranty", default="Five Years Service Warranty")
    guarantee = fields.Char(string="Guarantee", default="15 Days replace Guarantee")



    @api.depends('is_partially_paid', 'amount_due')
    def _compute_payment_status(self):
        for rec in self:
            if rec.is_partially_paid and rec.is_invoiced:
                rec.amount_due = rec.account_move.amount_residual
                if rec.account_move and rec.account_move.payment_state == 'not_paid':
                    rec.payment_status = 'unpaid'
                elif rec.account_move and rec.account_move.payment_state == 'paid':
                    rec.payment_status = 'paid'
                elif rec.account_move and rec.account_move.payment_state == 'partial':
                    rec.payment_status = 'partially_paid'
            else:
                rec.payment_status = 'paid'
                rec.amount_due = 0

    @api.model
    def search_custom_paid_order_ids(self, config_id, selectedPaymentStatus, domain, limit, offset):
        """Search for 'paid' orders that satisfy the given domain, limit and offset."""
        default_domain = ['&', '&', ('payment_status', '=', selectedPaymentStatus), (
            'config_id', '=', config_id), '!', '|', ('state', '=', 'draft'), ('state', '=', 'cancelled')]
        real_domain = AND([domain, default_domain])
        orders = self.search(AND([domain, default_domain]),
                          limit=limit, offset=offset)
        totalCount = self.search_count(real_domain)
        return {'ids': orders.ids, 'totalCount': totalCount, 'orders': orders.read()}
    
    
    def _export_for_ui(self, order):
        res = super()._export_for_ui(order)
        res['amount_due'] = order.amount_due
        return res

    @api.model
    def _order_fields(self, ui_order):
        fields_return = super(PosOrder, self)._order_fields(ui_order)
        fields_return.update({
                'invoice_remark': ui_order.get('invoice_remark', False),
                'is_partially_paid': ui_order.get('is_partially_paid', False),
                'amount_due': ui_order.get('amount_due', 0)
            })
        return fields_return

    @ api.model
    def create_from_ui(self, orders, draft=False):
        data = return_data = super(
            PosOrder, self).create_from_ui(orders, draft)
        if type(data) == dict:
            order_ids = [res.get('id') for res in return_data.get('order_ids')]
        else:
            order_ids = [res.get('id') for res in data]
        order_objs = self.browse(order_ids)
        for order in order_objs:
            if order.account_move:
                order.account_move.partial_payment_remark = order.invoice_remark
                if order.is_partially_paid:
                    order.wk_order_amount = order.amount_total
                    order.amount_total = order.amount_paid
                    order.payment_status = 'partially_paid'
                if not order.amount_paid:
                    order.account_move.is_no_payment = True
                    order.payment_status = 'unpaid'

        return return_data

    def action_pos_order_paid(self):
        if self.is_partially_paid:
            self.write({'state': 'paid'})
        return super(PosOrder, self).action_pos_order_paid()
