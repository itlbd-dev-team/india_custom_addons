/* Copyright (c) 2016-Present Webkul Software Pvt. Ltd. (<https://webkul.com/>) */
/* See LICENSE file for full copyright and licensing details. */
/* License URL : <https://store.webkul.com/license.html/> */

odoo.define("wk_pos_partial_payment.ticket_screens", function (require) {
    "use strict";
  
    const TicketScreen = require("point_of_sale.TicketScreen");
    const models = require("point_of_sale.models");
    const Registries = require("point_of_sale.Registries");
    var core = require("web.core");
    var _t = core._t;
  
    const PosResTicketScreen = (TicketScreen) =>
      class extends TicketScreen {
        getAmountDue(order) {
          var self = this;
          if (self.selectedPaymentStatus){
            var order_cust = self.posOrders.filter(a=>a.id == order.backendId)
            if (order_cust.length)
            return this.env.pos.format_currency(
              order_cust[0].amount_due
            );
            else  return this.env.pos.format_currency(0);
          }
          else return this.env.pos.format_currency(0);
        }
  
        getPaymentStatus(){
          var self = this;
          var statusMapping = {
              'paid': _t('Paid'),
              'unpaid': _t('Unpaid'),
              'partially_paid': _t('Partially Paid'),
          }
          if (self.selectedPaymentStatus)
          return statusMapping[self.selectedPaymentStatus]
          else return false
        }
  
  
        async onPaymentStateChanged(ev) {
          var self = this;
          const value = ev.target.value;
          this.selectedPaymentStatus = value;
          if (!this.selectedPaymentStatus)
            this._state.ui.filter = "ACTIVE_ORDERS";
          else this._state.ui.filter = "SYNCED";
          await this._fetchCustomSyncedOrders();
          this.render();
        }
  
        async _fetchCustomSyncedOrders() {
          var self = this;
          const domain = this._computeSyncedOrdersDomain();
          const limit = this._state.syncedOrders.nPerPage;
          const offset =
            (this._state.syncedOrders.currentPage - 1) *
            this._state.syncedOrders.nPerPage;
          const { ids, totalCount, orders } = await this.rpc({
            model: "pos.order",
            method: "search_custom_paid_order_ids",
            kwargs: {
              config_id: this.env.pos.config.id,
              selectedPaymentStatus: self.selectedPaymentStatus,
              domain,
              limit,
              offset,
            },
            context: this.env.session.user_context,
          });
          self.posOrders = orders;
          const idsNotInCache = ids.filter(
            (id) => !(id in this._state.syncedOrders.cache)
          );
          if (idsNotInCache.length > 0) {
            const fetchedOrders = await this.rpc({
              model: "pos.order",
              method: "export_for_ui",
              args: [idsNotInCache],
              context: this.env.session.user_context,
            });
            // Check for missing products and partners and load them in the PoS
            await this.env.pos._loadMissingProducts(fetchedOrders);
            await this.env.pos._loadMissingPartners(fetchedOrders);
            // Cache these fetched orders so that next time, no need to fetch
            // them again, unless invalidated. See `_onInvoiceOrder`.
            fetchedOrders.forEach((order) => {
              this._state.syncedOrders.cache[order.id] = new models.Order(
                {},
                { pos: this.env.pos, json: order }
              );
            });
          }
          this._state.syncedOrders.totalCount = totalCount;
          this._state.syncedOrders.toShow = ids.map(
            (id) => this._state.syncedOrders.cache[id]
          );
        }
      };
    Registries.Component.extend(TicketScreen, PosResTicketScreen);
  
    return TicketScreen;
  });
  