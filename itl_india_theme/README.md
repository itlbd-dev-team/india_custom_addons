# ITL India Theme (Odoo 16)

ITL backend theme for the India database, matching `custom_login_page`
(custom_itl_module).

## Start-button sidebar (same as custom_login_page)
- Odoo's default start (apps grid) button, top-left, opens a slide-out
  drawer listing the apps, with a search box; the current app is highlighted
- Click an app to open it (the drawer closes); click the start button again,
  the backdrop, the x or press Esc to close
- Apps without their own icon show the ITL logo
- The top-bar section menus (sub-menus of the current app) stay as in
  standard Odoo
- Files: `static/src/js/navbar_patch.js`, `static/src/xml/navbar.xml`,
  `static/src/scss/sidebar_theme.scss`

## Login page (same design as custom_login_page)
- Split-screen login / reset password / sign up page
  (`views/web_login.xml`, `static/src/scss/login.scss`)
- Company name and logo come from the current company
- Optional background image: Settings > Companies > Login Background
  (field `itl_login_background`, served by `/itl_india_theme/login_background`;
  without an image the navy gradient is shown)

## Colours and backend polish
- Buttons in the ITL orange `#e18c49`, same as custom_login_page
  (`static/src/scss/itl_buttons.scss`)
- ITL navy on the top bar, form view tabs (same colour as the header), search,
  list and form views (`itl_colors.scss`)
- Hover effects on buttons, dropdowns, breadcrumbs, view switcher, list rows,
  sortable headers, group rows, stat buttons, kanban cards and settings
  boxes; sticky list header; rounded form sheets with accented separators
  and tabs (`backend_ui.scss`)

## Install / upgrade
0. If the old `aminul_sidebar_theme` is installed, uninstall it first
   (this module is its renamed successor).
1. Put the `itl_india_theme` folder in the addons path.
2. Install or upgrade "ITL India Theme" (Apps, or `-u itl_india_theme`).
3. Restart the Odoo service (a running server keeps serving the old styles),
   then hard-refresh the browser (Ctrl+Shift+R).
