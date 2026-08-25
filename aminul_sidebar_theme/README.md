# Aminul Sidebar Backend Theme (Odoo 16)

Turns the default horizontal top-menu into a clickable, collapsible left
sidebar - similar in spirit to `neway_theme_nw`, built as an original,
lightweight module (no core JS/QWeb files are overridden, only patched via
the standard `main_components` registry, so it's safe to install alongside
other apps/themes and to upgrade Odoo).

## What it does
- Renders every app + its full menu/sub-menu tree as a sidebar (OWL component)
- Click an app or a menu with children to expand/collapse it
- Click a leaf menu to navigate (same as the default top menu would)
- Collapse the whole sidebar to icon-only; hover a section for a flyout
- Remembers collapsed state and which sections were open (localStorage)
- On phones/small tablets it becomes a swipe-in drawer with a hamburger button
- Hides the default horizontal menu bar via CSS (kept as-is otherwise, so the
  top navbar's apps switcher, search, and systray icons still work normally)
- Adds two small options under Settings > General Settings > Sidebar Theme:
  dark sidebar toggle, start-collapsed toggle (data model, hook up the CSS
  class/JS read as needed for your instance)
- If an app has no custom icon set (`webIconData`), the sidebar falls back
  to the ITL logo instead of a generic folder icon
- ITL brand colors (navy `#252a48`, sampled from the logo) applied across:
  top header/navbar, sidebar, primary buttons, tree/list view header +
  row hover/selection, search view facets/panel, and the form view (input
  focus, links, notebook tabs with hover + active-tab color, and the
  statusbar/status-bar buttons) - see `static/src/scss/itl_colors.scss`

## Files added for ITL branding
```
static/src/img/itl_logo.png       # fallback app icon in the sidebar
static/src/scss/itl_colors.scss   # all the color overrides described above
static/description/icon.png       # module icon shown in the Apps list (ITL logo on navy)
```
All theme colors are SCSS variables at the top of `itl_colors.scss`
(`$itl-primary`, `$itl-primary-dark`, `$itl-primary-light`) - change those
three to retint everything in one place.

## Install
1. Copy the `aminul_sidebar_theme` folder into your Odoo 16 addons path.
2. Restart the Odoo service, then Activate developer mode and update the
   apps list (Apps > Update Apps List).
3. Search for "Aminul Sidebar Backend Theme" and install it.
4. Hard-refresh the browser (Ctrl+Shift+R) so new JS/SCSS assets load.

## Structure
```
aminul_sidebar_theme/
├── __init__.py
├── __manifest__.py
├── models/
│   └── res_config_settings.py      # two config toggles (dark, start collapsed)
├── views/
│   └── res_config_settings_views.xml
└── static/
    ├── description/
    │   ├── icon.png
    │   └── index.html
    └── src/
        ├── js/sidebar.js           # OWL component, registered in main_components
        ├── scss/sidebar_theme.scss # layout, collapse, mobile drawer, flyouts
        └── xml/sidebar.xml         # sidebar + recursive menu-item templates
```

## Notes / things to sanity-check on your instance
- Built against the standard Odoo 16.0 `menu` service API
  (`getApps`, `getMenuAsTree`, `getCurrentApp`, `selectMenu`, and the
  `MENUS:APP-CHANGED` bus event). These are core, stable APIs for 16.0, but
  if you're on a heavily patched/enterprise build, test after install.
- The "active leaf menu" highlight degrades gracefully (falls back to
  app-level highlighting only) if `getCurrentMenu` isn't present in your
  build - it won't break anything either way.
- Sidebar width, colors, and breakpoints are plain SCSS variables at the top
  of `sidebar_theme.scss` - change those to reskin/rebrand quickly.
- To actually apply the dark-mode setting from Settings, wire the
  `sidebar_theme_dark_mode` config parameter into the sidebar's root class
  (e.g. read it once via `useService("orm")`/session info in `setup()` and
  add `o_aminul_sidebar_light`/dark classes) - the settings fields and CSS
  hook are already there; only that last read-and-apply wire-up is left as
  a one-line customization point.
