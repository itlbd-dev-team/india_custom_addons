/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { ControlPanel } from "@web/search/control_panel/control_panel";
import { ChatterTopbar } from "@mail/components/chatter_topbar/chatter_topbar";

/**
 * Chatter (log, messages, activities) is HIDDEN when a form opens.
 * "Show Chatter" (form control panel) shows it, "Hide Chatter" (chatter top
 * bar) hides it again. State is one <body> class; chatter_toggle.scss does
 * the hiding. Every newly opened view starts hidden again.
 */
const SHOWN = "o_itl_india_chatter_shown";

export function setItlChatterShown(shown) {
    document.body.classList.toggle(SHOWN, Boolean(shown));
}

patch(ControlPanel.prototype, "itl_india_theme.ChatterShow", {
    setup() {
        this._super(...arguments);
        setItlChatterShown(false);
    },

    itlShowChatter() {
        setItlChatterShown(true);
    },
});

patch(ChatterTopbar.prototype, "itl_india_theme.ChatterHide", {
    itlHideChatter() {
        setItlChatterShown(false);
    },
});
