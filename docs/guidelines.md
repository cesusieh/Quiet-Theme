# Quiet Theme — Design Guidelines

**Guide version:** 1.8 · **Updated:** December 15, 2026 · **Status:** approved direction

Quiet Theme creates a dark, simple and readable desktop. Content comes first; surfaces and interaction states provide structure. This document is the authoritative record of design decisions.

## 1. Visual direction

Use a shared dark canvas, comfortable density, solid surfaces, soft corners and flat styling. Separate areas through fill, spacing and position. Remove decorative separators, borders, shadows, transparency and blur while preserving functional indicators.

Use the system typeface and the complete Adwaita icon set. Keep the native GNOME top bar. Notifications should be visually quiet, the OSD compact and the native media cover larger. Use 220 ms as the reference for gentle transitions. Preserve the user's accent color, wallpaper and accessibility settings.

These rules include all approved choices and subsequent corrections. There is no separate preferences file or form to consult. Implement the current rules directly; do not restore earlier floating-panel or gray-folder proposals.

For agents:

- Change only the requested property. Radius changes do not imply changes to padding, icons, font sizes or timing.
- Preserve actions, keyboard focus, contrast and unrelated user settings.
- Check sources, generated files and the installed theme when relevant.
- Distinguish working implementation from application-dependent behavior.

## 2. Color and surfaces

### 2.1 Tokens

| Token | Value | Role |
| --- | --- | --- |
| `canvas` | `#161616` | Windows, content and sidebars. |
| `surface` | `#262626` | Active headers, menus, popovers, dialogs and notifications. |
| `surface-raised` | `#393939` | Cards, raised controls and neutral selection. |
| `surface-hover` | `#484848` | Hover states that need another layer. |
| `text-primary` | `#FFFFFF` | Main content, headings and actions. |
| `text-secondary` | `#DDE1E6` | Descriptions, supporting information and secondary icons. |
| `text-disabled` | `#6F6F6F` | Unavailable elements; never essential active text. |
| `accent` | Dynamic | The system accent color (GNOME Appearance or the settings portal). |
| `semantic` | Application native | Error, warning, success and other meaningful states. |

Tokens describe roles. Native opacity and derived colors may remain appropriate for particular states.

### 2.2 Hierarchy

Use `canvas` for both content and navigation. Bazaar, Pods and Nautilus should share this dark base. Active headers use `surface`; inactive headers return to `canvas`. Menus and dialogs use a separate solid `surface`. Cards and controls use `surface-raised`.

Do not brighten an entire window to `#393939` or invent a different background for each application solely for decoration.

### 2.3 Accent color

Use native accent background/foreground pairs for primary actions and active switches. Preserve visible keyboard focus. Active icons on neutral surfaces may use the native derived accent for contrast. File and row selection stays neutral at `#393939`, with focus indicated separately.

The volume OSD uses the **direct accent color**, without mixing it with white:

```css
.osd-window .level {
  -barlevel-active-background-color: -st-accent-color;
}
```

For custom GTK 4/libadwaita components:

```css
button.suggested-action {
  background-color: var(--accent-bg-color);
  color: var(--accent-fg-color);
}
```

Never hardcode blue or cyan to simulate the user's accent. Terminal ANSI colors (section 2.5) are independent of GNOME preferences. Native lighter text or focus colors are functional derivatives, not extra decorative accents. See the [libadwaita CSS variables reference](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/main/css-variables.html).

### 2.4 Semantic colors and content

Keep errors red and warnings yellow where the application uses those meanings. Do not turn every state blue or gray. Covers, photos, banners, logos and application icons are content; a purple Bazaar banner does not indicate a theme failure.

Terminal and other non-GTK palettes are independent of desktop accent colors and CSS; use section 2.5.

### 2.5 Frio luminoso palette for non-GTK apps

**Frio luminoso** is the approved palette for apps that need colors of their own outside GTK, such as the terminal, the shell prompt, file listings or compositor borders. It is a reference, not part of the theme: GTK 3, GTK 4, Steam and GNOME Shell keep the system accent and never use these colors. Except for the Noctalia module (`noctalia/`), the repository ships no per-app files for it; configure each app in the user's own dotfiles from this table.

| Token | Value | Use |
| --- | --- | --- |
| `frio-purple` | `#B084FF` | Host name, cursor, active tab, active border, first mark. ANSI `color5`. |
| `frio-blue` | `#27B4FF` | Directories, paths, links and selection. ANSI `color4`. |
| `frio-green` | `#28E981` | Git branch and positive Git states, third mark. ANSI `color2`. |
| `frio-purple-light` | `#D0A6FF` | Purple as text or thin icons on `surface-raised`. ANSI `color13`. |
| `frio-blue-light` | `#70D0FF` | Bright blue. ANSI `color12`. |
| `frio-green-light` | `#73FFAB` | Bright green. ANSI `color10`. |
| `frio-fg` | `#F4F4F4` | Terminal foreground and commands. |
| `frio-on-accent` | `#161616` | Text on any Frio luminoso fill. White on these colors is below 2.8:1; never use it. |

Backgrounds and neutral layers reuse section 2.1: `canvas` `#161616`, `surface` `#262626`, `surface-raised` `#393939`. The user name in the prompt stays neutral so only the host carries purple.

Contrast on `canvas`: purple 6.54:1, blue 7.81:1, green 11.26:1. On `surface-raised`, purple drops to 4.17:1; use `frio-purple-light` (5.82:1) for text there.

Prompts and file listers must use the ANSI slots above (host `magenta`, directories and path `blue`, Git `green`) instead of their own RGB values, so the terminal palette controls them.

#### Kitty

| Option | Value |
| --- | --- |
| `foreground` / `background` | `#F4F4F4` / `#161616` |
| `cursor` / `cursor_text_color` | `#B084FF` / `#161616` |
| `selection_foreground` / `selection_background` | `#161616` / `#27B4FF` |
| `url_color` | `#27B4FF` |
| `active_border_color` / `inactive_border_color` | `#B084FF` / `#393939` |
| `bell_border_color` / `visual_bell_color` | `#FFC247` / `#514124` |
| `active_tab_foreground` / `active_tab_background` | `#161616` / `#B084FF` |
| `inactive_tab_foreground` / `inactive_tab_background` | `#B8BDC2` / `#262626` |
| `tab_bar_background` / `tab_bar_margin_color` | `#161616` / `#161616` |
| `mark1_foreground` / `mark1_background` | `#161616` / `#B084FF` |
| `mark2_foreground` / `mark2_background` | `#161616` / `#27B4FF` |
| `mark3_foreground` / `mark3_background` | `#161616` / `#28E981` |

| ANSI | Normal (`color0`–`color7`) | Bright (`color8`–`color15`) |
| --- | --- | --- |
| Black | `#707070` | `#9C9C9C` |
| Red | `#FF5F88` | `#FF8AA9` |
| Green | `#28E981` | `#73FFAB` |
| Yellow | `#F7C867` | `#FFE29B` |
| Blue | `#27B4FF` | `#70D0FF` |
| Magenta | `#B084FF` | `#D0A6FF` |
| Cyan | `#35DAE6` | `#86EEF1` |
| White | `#D7DCE0` | `#F4F4F4` |

Colors 16–255 keep Kitty's default table. Red, yellow, cyan, black and white carry over from the previous palette until a full review of the ANSI set.

#### Hyprland

Hyprland 0.57+ is configured in Lua (`~/.config/hypr/hyprland.lua`). Active border `#B084FF`, inactive border `#393939`, rounding 12 to match GTK windows:

```lua
hl.config({
    general = {
        col = {
            active_border   = "rgba(b084ffff)",
            inactive_border = "rgba(393939ff)",
        },
    },
    decoration = {
        rounding = 12,
    },
})
```

A purple-to-blue gradient is an approved option for the active border: `active_border = { colors = {"rgba(b084ffff)", "rgba(27b4ffff)"}, angle = 45 }`.

#### Noctalia

The `noctalia/` module keeps the shell neutral: `primary` `#DDE1E6`, `secondary` `#B8BDC2`, with surfaces from section 2.1 and the ANSI colors above. `frio-purple` is the `tertiary` role, reserved for small marks such as the focused workspace. Do not use it as the fill of buttons, switches or tabs.

## 3. Geometry and spacing

### 3.1 Corners

| Component | Radius |
| --- | --- |
| GTK windows, the GNOME window-corner extension and Hyprland `decoration.rounding` | 12 px. |
| Main Shell menus and quick settings | 24 px. |
| GTK popovers | 12 px. |
| Cards, notifications, Shell dialogs and OSD | 12 px. |
| Input fields and media covers | 12 px. |
| Switches, circles, pills and split controls | Preserve native functional geometry. |

The base token is `radius-base = 12 px`. Replace former 16 px radii with 12 px; keep 24 px Shell menus and native circles/pills. Do not change 16 px padding, fonts or icons as part of that rule. Values are logical pixels. Preserve native maximized/tiled window behavior and joined edges in split controls. Never apply a universal radius to every widget.

### 3.2 Spacing

Use comfortable density and a reference scale of **4, 8, 12, 16 and 24 px** for new components. Use 4–8 px for closely related text, 8–12 px between related controls and 16–24 px for card margins and group separation. Do not indiscriminately rewrite existing widget spacing.

When labels are clipped, adjust width or layout before reducing text size. Check Portuguese strings and enlarged text.

### 3.3 Borders and shadows

Keep the appearance flat. Remove decorative lines between notifications and calendars, navigation groups and menu items. Preserve resize areas, keyboard focus, errors and other interaction indicators. Prefer a solid card with surrounding space over strong shadows or permanent colored outlines.

## 4. Typography and icons

Use the system font family and scale. Native hierarchy and weight distinguish headings, body text and captions. Avoid excessive bold text, long uppercase passages and small essential descriptions. Support enlarged text.

Use **Adwaita in full**, including folders and symbolic icons. Do not install project-specific folder replacements or recolor logos and covers. Status icons may follow the accent when active; semantic colors remain available. Icon themes are separate from application CSS.

The brand mark is a soft-cornered square frame rotated exactly **45°**, forming a symmetrical upright diamond. Align its vertices to the horizontal and vertical axes. The document reference is 24 × 24 px, a 4 px stroke and a 5 px corner radius. Vertically center the mark beside the project name. This geometry is independent of control radius tokens.

## 5. Components

Sections 5.1, 5.2, 5.5–5.7 and 5.11 apply only to the optional GNOME module (`gnome/`).

### 5.1 Top bar

Keep the native GNOME base appearance. Add no theme-specific color, rounding, shadows or margins. Do not apply the 12 px radius token to the panel. Do not enable floating Dash to Panel appearance. Preserve the user's extensions, panel position, items and functions.

### 5.2 Quick settings

Use `surface` for the menu and `surface-raised` for controls. Active toggles retain neutral backgrounds and accent icons. Split controls must look joined. Show focus during keyboard navigation; avoid a bottom border on only the left half that produces an L-shaped outline.

### 5.3 Lists, files and selection

Content and sidebars use `canvas`; selection uses `surface-raised`. Hover may use an appropriate interaction gray. Selection remains recognizable in inactive windows. Keep keyboard focus separate and visible, and preserve native text selection behavior.

### 5.4 Buttons and fields

Primary actions use accent fill; secondary actions use neutral surfaces; destructive actions retain their semantics. Fields are quiet at rest and clear when focused. Error messages must explain the issue rather than relying on color alone. Disabled controls should not look available.

### 5.5 Notifications

Use solid, flat cards with a clear source/title/message hierarchy. Quiet appearance is a visual choice: never enable Do Not Disturb, mute sounds or hide application actions as a side effect of theme styling.

### 5.6 Media

Use the native MPRIS card with a **68 px** cover when supplied by the player. Keep artwork colors and use the normal fallback icon when no cover exists. Do not fabricate artwork or duplicate controls. A separate music capsule requires a separate implementation decision.

### 5.7 Volume and brightness

Keep the OSD compact, solid and flat, with **12 px** corners. Reference dimensions: **18 px** icon, **12 × 16 px** padding, **4 px** track height and **130 px** minimum track width. Volume fill uses the direct accent color. Preserve native over-amplification semantics and volume behavior.

### 5.8 Progress

Prefer a thin, continuous track with accent fill. GTK uses a 4 px reference height. Do not turn indeterminate activity into an invented percentage or hide ongoing work.

### 5.9 Empty states

Use a quiet icon, short message and little decoration in owned components or application-specific changes. Global CSS must never hide create, connect or recovery actions to make an empty state look cleaner.

### 5.10 Context menus

Group items through space. Remove decorative section lines whether they come from `separator` widgets or list-row borders. Preserve shortcuts, disabled items, hover, focus and all available actions. Verify CSS in a fresh application instance; do not terminate user terminals or processes just to refresh styling.

### 5.11 ArcMenu

Disable ArcMenu's own theme override so it follows the Shell theme. Use background `#161616`, search `#262626`, search hover/focus `#303030` and selection `#393939`. Menu, search and items have 12 px corners, with no borders or shadows. Indicate focus through a surface change without losing active-item identification.

ArcMenu is an approved typography exception: **16 px** for menu and search text. Do not propagate this size to other components.

### 5.12 Steam / AdwSteamGtk

Use `steam/steam.css` through AdwSteamGtk over Adwaita for Steam; desktop GTK CSS does not replace this integration. Use the same canvas, surface and card colors with 12 px corners. Remove decorative shadows/outlines through base-theme tokens while preserving focus, semantic colors, artwork and game content.

Preserve existing AdwSteamGtk options and custom CSS: append the Quiet block instead of replacing the file. Its installer resolves the automatic accent color; reapply after changing the accent. Do not promise live synchronization. Integration was checked with AdwSteamGtk 0.9.0. Library, chat and overlay are covered by the base mechanism; store, community and profile web pages have separate limits. See [Adwaita for Steam](https://github.com/tkashkin/Adwaita-for-Steam).

Let the user restart Steam; never stop games or sessions automatically.

## 6. Motion

Use **220 ms** for gentle control transitions, favoring small fill/state changes over decorative movement. Respect reduced-motion preferences; GTK 4 transitions are restricted accordingly. Application/Shell animations remain under their own control. Do not change the user's global animation preference.

## 7. Readability and accessibility

Use **4.5:1** as the reference minimum for essential normal text and **3:1** for large text, following WCAG size/weight definitions. Disabled controls have specific treatment; this does not justify dim active content. See the [W3C contrast reference](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).

| Opaque background | White `#FFFFFF` | Secondary `#DDE1E6` |
| --- | --- | --- |
| `#161616` | 18.10:1 | 13.78:1 |
| `#262626` | 15.13:1 | 11.52:1 |
| `#393939` | 11.55:1 | 8.79:1 |

These approximate ratios do not validate overlays, images, transparency or derived colors. Check final rendered combinations. Test keyboard use, enlarged text, high contrast and accessible names using [GNOME accessibility guidance](https://developer.gnome.org/hig/guidelines/accessibility.html). Preserve functional indicators.

## 8. Implementation and installation policy

| Module | Scope and limits |
| --- | --- |
| `gtk/` (core) | GTK 3 overlay on Adwaita dark and GTK 4/libadwaita surface tokens. Works on any desktop; applications may override styles. |
| `gnome/` | Shell menu, notification and OSD CSS generated from the installed GNOME Shell 50.x; native panel base preserved. |
| `nix/` | Package and Home Manager module for the core; alternative to `install.sh`. |
| Flatpak (README section) | Read-only access to installed CSS/theme; restart applications; runtimes and app styles can differ. |
| `noctalia/` | Noctalia 5.x palette and focused-workspace color; copied manually. |
| `steam/` | AdwSteamGtk custom CSS. |
| Icons | Select existing Adwaita; no custom folder pack. |

`install.sh` installs the core: it copies `gtk/` to `~/.local/share/themes/Quiet`, prepends a managed import to `~/.config/gtk-4.0/gtk.css`, sets the GTK 3 theme and dark preference through `gsettings` when available and creates `~/.config/gtk-3.0/settings.ini` only when absent. Uninstall removes only what it created and preserves later user edits. Installing over a 0.2.0 installation (theme id `Oxocarbon`) migrates it automatically.

GNOME extension settings (ArcMenu theme override, Rounded Window Corners at 12 px with zero shadow opacity and border width) are documented commands in `gnome/README.md`, not an automatic helper. Never install extensions automatically. Preserve accent color, wallpaper, fonts, reduced motion, sounds and Do Not Disturb.

On Hyprland, libadwaita reads the dark preference and accent through the settings portal: `xdg-desktop-portal-gtk` must run next to `xdg-desktop-portal-hyprland`. Match `decoration.rounding` in `hyprland.lua` to the 12 px window radius.

Public branding and the theme identifier are both Quiet. `Oxocarbon`, the identifier up to 0.2.0, survives only in the install.sh migration.

## 9. Project documents and maintenance

- [agents.md](agents.md): agent instructions.
- [guidelines.md](guidelines.md): authoritative English design rules, text only.
- [gtk/](../gtk/): the core theme; [gnome/](../gnome/), [nix/](../nix/), [noctalia/](../noctalia/) and [steam/](../steam/): optional modules.

Keep `docs/` limited to these two files. Do not add images, generated documentation or PDFs, and do not write comments in code.

Run from the repository root:

```bash
sh -n install.sh
sh install.sh && sh install.sh uninstall   # use a temporary HOME when testing
python3 gnome/build.py                   # GNOME module only
nix flake check                          # Nix module only
```

## 10. Delivery review

- Keep the shared `#161616` canvas and clear surface roles.
- Check dynamic accents, direct volume fill and semantic colors.
- Keep solid, flat styling without decorative separators.
- Verify focus, text, selection, disabled states and actions.
- Check Portuguese strings, enlarged text, keyboard use, high contrast and reduced motion.
- Verify GTK 3, GTK 4 and Flatpak separately, on Hyprland and, when the GNOME module changes, on GNOME.
- Identify prototypes, implemented behavior and application-dependent limits accurately.
- Verify installation and rollback preserve earlier preferences and later user edits.
