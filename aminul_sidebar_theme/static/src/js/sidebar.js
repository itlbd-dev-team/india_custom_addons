/** @odoo-module **/

import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { Component, useState, onWillStart, onMounted, onWillUnmount } from "@odoo/owl";

const STORAGE_COLLAPSED = "aminul_sidebar_theme.collapsed";
const STORAGE_OPEN_IDS = "aminul_sidebar_theme.open_ids";

export class AminulSidebar extends Component {
    setup() {
        this.menuService = useService("menu");
        this.user = useService("user");

        let openIds = [];
        try {
            openIds = JSON.parse(localStorage.getItem(STORAGE_OPEN_IDS) || "[]");
        } catch {
            openIds = [];
        }

        this.state = useState({
            collapsed: localStorage.getItem(STORAGE_COLLAPSED) === "1",
            mobileOpen: false,
            openIds: new Set(openIds),
            currentAppId: null,
            currentMenuId: null,
        });

        onWillStart(() => {
            this.apps = this.menuService.getApps() || [];
            const current = this.menuService.getCurrentApp();
            if (current) {
                this.state.currentAppId = current.id;
                this.state.openIds.add(current.id);
            }
        });

        this._onAppChanged = () => {
            const current = this.menuService.getCurrentApp();
            this.state.currentAppId = current ? current.id : null;
            const currentMenu = this.menuService.getMenu(
                this.menuService.getCurrentMenu ? this.menuService.getCurrentMenu() : null
            );
            this.state.currentMenuId = currentMenu ? currentMenu.id : null;
            if (current) {
                this.state.openIds.add(current.id);
                this._persistOpenIds();
            }
        };

        onMounted(() => {
            this.env.bus.addEventListener("MENUS:APP-CHANGED", this._onAppChanged);
            document.body.classList.add("o_aminul_sidebar_active");
            this._syncBodyCollapsedClass();
        });
        onWillUnmount(() => {
            this.env.bus.removeEventListener("MENUS:APP-CHANGED", this._onAppChanged);
            document.body.classList.remove(
                "o_aminul_sidebar_active",
                "o_aminul_sidebar_body_collapsed"
            );
        });
    }

    _syncBodyCollapsedClass() {
        document.body.classList.toggle(
            "o_aminul_sidebar_body_collapsed",
            this.state.collapsed
        );
    }

    // ---- helpers -------------------------------------------------

    getChildren(menu) {
        const full = this.menuService.getMenuAsTree(menu.id);
        return (full && full.childrenTree) || [];
    }

    hasChildren(menu) {
        return this.getChildren(menu).length > 0;
    }

    isOpen(menu) {
        return this.state.openIds.has(menu.id);
    }

    isActiveApp(menu) {
        return this.state.currentAppId === menu.id;
    }

    isActiveLeaf(menu) {
        return this.state.currentMenuId === menu.id;
    }

    _persistOpenIds() {
        localStorage.setItem(
            STORAGE_OPEN_IDS,
            JSON.stringify(Array.from(this.state.openIds))
        );
    }

    // ---- interactions ----------------------------------------------

    toggleCollapsed() {
        this.state.collapsed = !this.state.collapsed;
        localStorage.setItem(STORAGE_COLLAPSED, this.state.collapsed ? "1" : "0");
        this._syncBodyCollapsedClass();
    }

    toggleMobile() {
        this.state.mobileOpen = !this.state.mobileOpen;
    }

    toggleSection(menu, ev) {
        if (ev) {
            ev.stopPropagation();
        }
        if (this.state.openIds.has(menu.id)) {
            this.state.openIds.delete(menu.id);
        } else {
            this.state.openIds.add(menu.id);
        }
        this._persistOpenIds();
    }

    async onClickMenu(menu) {
        const children = this.getChildren(menu);
        if (children.length && !menu.actionID) {
            // Section header with no direct action: just expand/collapse it.
            this.toggleSection(menu);
            return;
        }
        await this.menuService.selectMenu(menu);
        this.state.currentMenuId = menu.id;
        this.state.mobileOpen = false;
    }
}

AminulSidebar.template = "aminul_sidebar_theme.Sidebar";
AminulSidebar.props = {};

registry.category("main_components").add("AminulSidebar", {
    Component: AminulSidebar,
});
