/** @odoo-module **/

import { NavBar } from "@web/webclient/navbar/navbar";
import { patch } from "@web/core/utils/patch";
import { useService } from "@web/core/utils/hooks";
import { useState, useExternalListener } from "@odoo/owl";

const ITL_ICON = "/itl_india_theme/static/src/img/itl_logo.png";

/**
 * ITL start-button sidebar (same as custom_login_page): the default apps
 * (grid) button in the top-left opens a slide-out menu on the left listing
 * the apps, with a search box. Clicking an app opens it and closes the
 * sidebar; clicking the start button again, the backdrop, x or Esc closes it.
 *
 * Note: no getters here - OWL copies component properties while rendering
 * and a getter-only property makes the whole web client crash (white page).
 */
patch(NavBar.prototype, "itl_india_theme.ItlSidebar", {
    setup() {
        this._super(...arguments);
        this.itlCompanyService = useService("company");
        this.itlSidebar = useState({ open: false, search: "" });
        useExternalListener(window, "keydown", (ev) => {
            if (ev.key === "Escape" && this.itlSidebar.open) {
                this.closeItlSidebar();
            }
        });
    },

    toggleItlSidebar() {
        if (this.itlSidebar.open) {
            this.closeItlSidebar();
        } else {
            this.itlSidebar.open = true;
        }
    },

    closeItlSidebar() {
        this.itlSidebar.open = false;
        this.itlSidebar.search = "";
    },

    onItlSearch(ev) {
        this.itlSidebar.search = ev.target.value || "";
    },

    itlCompanyName() {
        const company = this.itlCompanyService && this.itlCompanyService.currentCompany;
        return (company && company.name) || "ITL";
    },

    getItlApps() {
        const q = this.itlSidebar.search.trim().toLowerCase();
        const apps = this.menuService.getApps();
        return q ? apps.filter((app) => app.name.toLowerCase().includes(q)) : apps;
    },

    itlIsCurrentApp(app) {
        const current = this.menuService.getCurrentApp();
        return Boolean(current && current.id === app.id);
    },

    itlAppIcon(app) {
        const data = app.webIconData;
        if (data) {
            if (data.startsWith("data:image") || data.startsWith("/")) {
                return data;
            }
            const prefix = data.startsWith("P") ? "data:image/svg+xml;base64," : "data:image/png;base64,";
            return prefix + data.replace(/\s/g, "");
        }
        if (app.webIcon && typeof app.webIcon === "string") {
            const parts = app.webIcon.split(",");
            if (parts.length === 2 && parts[1].includes(".")) {
                return `/${parts[0].trim()}/${parts[1].trim()}`;
            }
        }
        // App without its own icon -> ITL logo
        return ITL_ICON;
    },

    onItlIconError(ev) {
        ev.target.onerror = null;
        ev.target.src = ITL_ICON;
    },

    async onItlMenuClick(app) {
        this.closeItlSidebar();
        await this.menuService.selectMenu(app);
    },
});
