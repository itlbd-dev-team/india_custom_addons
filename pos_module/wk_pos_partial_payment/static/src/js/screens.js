/* Copyright (c) 2016-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>) */
/* See LICENSE file for full copyright and licensing details. */
/* License URL : <https://store.webkul.com/license.html/> */

odoo.define('wk_pos_partial_payment.screens', function (require) {
    "use strict";

    const PaymentScreen = require('point_of_sale.PaymentScreen');
    const Registries = require('point_of_sale.Registries');
    var core = require('web.core');
    var _t = core._t;

    const PosResPaymentScreen = (PaymentScreen) =>
        class extends PaymentScreen {
            setup() {
                super.setup();
                owl.onMounted(this.set_partial_payment_conf);

            }
            set_partial_payment_conf() {
                var order = this.env.pos.get_order();
                if (order && order.get_total_with_tax() > 0)
                    $('.partial-payment-remark').show();
                else
                    $('.partial-payment-remark').hide();
                this.check_partial_payment_criteria();
            }
            focus_in_description(event) {
                var self = this;
                $('body').off('keypress', self.keyboard_handler);
                $('body').off('keydown', self.keyboard_keydown_handler);
            }
            focus_out_description(event) {
                var self = this;
                $('body').on('keypress', self.keyboard_handler);
                $('body').on('keydown', self.keyboard_keydown_handler);
            }
            keyup_description(event) {
                this.check_partial_payment_criteria();
            }
            check_partial_payment_criteria() {
                var self = this;
                var $elvalidate = $('.next');
                var order = self.env.pos.get_order();
                var client = order.get_partner();
                if (!self.env.pos.config.partial_payment)
                    $elvalidate.removeClass('highlight');
                else if (client != null && order.get_due() > 0 && order.is_to_invoice() && $('#partial_payment_description').val() != '') {
                    if (!client.prevent_partial_payment)
                        $elvalidate.addClass('highlight');
                    else
                        $elvalidate.removeClass('highlight');
                }
                else if (order.is_to_invoice() && $('#partial_payment_description').val() == '')
                    $elvalidate.removeClass('highlight');
                else if (order.get_due() != 0)
                    $elvalidate.removeClass('highlight');
                else if (order.get_due() == 0 && order.get_total_with_tax() != 0)
                    $elvalidate.addClass('highlight');
            }
            toggleIsToInvoice() {
                super.toggleIsToInvoice();
                this.check_partial_payment_criteria();
            }
            async  _isOrderValid(isForceValidate) {
               var res = await super._isOrderValid(isForceValidate)
                var self=this
                var order = self.env.pos.get_order();
                if (!res && self.env.pos.config.partial_payment){
                    if (!order.is_paid() && !order.is_to_invoice()) {
                        self.showPopup('WkPPAlertPopUp', {
                            'title': _t('Cannot Validate This Order!!!'),
                            'body': _t("You need to set Invoice for validating Partial Payments."),
                        });
                        return false;

                    }
                    if (order.is_to_invoice()) {
                        if (!order.get_partner()) {

                            this.showPopup('ErrorPopup', {
                                'title': _t('Customer Required!!'),
                                'body': _t('There must be customer selected for invoive type order.'),
                            });
                            return false;
                        }
                        if (order.get_partner() != null && order.get_due() > 0) {
                            if (order.get_partner().prevent_partial_payment) {
                                self.showPopup('WkPPAlertPopUp', {
                                    'title': _t('Cannot Validate This Order!!!'),
                                    'body': _t("Customer's Payment Term does not allow Partial Payments."),
                                });
                                return false;
                            }
                        } if ($('#partial_payment_description').val() == '') {
                            $("#partial_payment_description").css("background-color", "burlywood");
                            setTimeout(function () {
                                $("#partial_payment_description").css("background-color", "");
                            }, 100);
                            setTimeout(function () {
                                $("#partial_payment_description").css("background-color", "burlywood");
                            }, 200);
                            setTimeout(function () {
                                $("#partial_payment_description").css("background-color", "");
                            }, 300);
                            setTimeout(function () {
                                $("#partial_payment_description").css("background-color", "burlywood");
                            }, 400);
                            setTimeout(function () {
                                $("#partial_payment_description").css("background-color", "");
                            }, 500);
                            return false;
                        }
                    }
                    order.is_partially_paid = true;
                    return true
                    
                }
                else{
                    return res
                }
            }
        }
    Registries.Component.extend(PaymentScreen, PosResPaymentScreen);

    return PosResPaymentScreen;

});
