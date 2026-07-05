/* Copyright (c) 2016-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>) */
/* See LICENSE file for full copyright and licensing details. */
/* License URL : <https://store.webkul.com/license.html/> */

odoo.define('wk_pos_partial_payment.models', function (require) {
    "use strict";

    const { PosGlobalState, Order, Orderline, Payment } = require('point_of_sale.models');
    const Registries = require('point_of_sale.Registries');


    const PosPartialPaymentOrder = (Order) => class PosPartialPaymentOrder extends Order {
        constructor(obj, options) {
            super(...arguments);
            this.invoice_remark = '';
            this.is_partially_paid = false;
            this.amount_due = 0;
        }
        //@override
        export_as_JSON() {
            const json = super.export_as_JSON(...arguments);
            json.invoice_remark = this.invoice_remark;
            json.is_partially_paid = this.is_partially_paid;
            json.amount_due = this.amount_due;
            return json;
        }
        //@override
        init_from_JSON(json) {
            super.init_from_JSON(...arguments);
            this.invoice_remark = json.invoice_remark;
            this.is_partially_paid = json.is_partially_paid;
            this.amount_due = json.amount_due;
        }
    }
    Registries.Model.extend(Order, PosPartialPaymentOrder);
});