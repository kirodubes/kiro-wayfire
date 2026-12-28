# Changelog

All notable changes to **kiro-wayfire** are documented here.
Format: one dated entry per day (`YYYY.MM.DD`), newest first.

## 2026.12.28

### Updates now reach people who already use this edition

- **What Changed:** a new key or a fix in Kiro's `wayfire.ini` reaches existing users with the package update, at their next login, and everything
  they changed stays. Until now it reached new installs only. The shortcut overview (Super + Ctrl + S) and Kiro's scripts are kept current too.
- **Technical Details:** wayfire has no include, so `update-config.py` compares every option at login, before wayfire starts: what Kiro shipped when
  the file was last brought up to date, what the file says now, what Kiro ships now. Only an option that still has Kiro's old value follows.
  The first time, the starting point is the shipped version that looks most like the user's file. Colours from `set-theme.sh`, the installer's
  layout and the AZERTY shortcuts don't count as changes by the user. Options owned by Kirotux Wayfire Premium stay; what its Reset puts back is
  updated. A new shortcut on keys the user gave to something else is left out. Backups: `~/.config/wayfire/.kiro-before-update-*.ini`, the last five.
  Links and configs of the user's own are left alone. The recipe ships every version of `wayfire.ini` from the git history.
- **Tests:** `tests/test_update_config.py`: all shipped versions, QWERTY and AZERTY, end up current; user edits, Premium, links.
- **Files Modified:** `usr/bin/kiro-wayfire-session`, `usr/share/kiro-wayfire/update-config.py`, `tests/test_update_config.py`, `README.md`,
  `CLAUDE.md`, `CHANGELOG.md`; recipe `PKGBUILD`

## 2026.12.26

### What Changed
- **The logout menu covers every screen.** With windows open on more than one screen it was tiled between them like an ordinary window. New users get
  this by itself. In an existing `~/.config/wayfire.ini`, set under `[simple-tile]`:
  `tile_by_default = !(app_id is "org.archlinux.logout")`

### Technical Details
- `tile_by_default = all` also caught `archlinux-logout`, and it was a race whether the tiling or the full screen won.
- Tested on riker (NVIDIA, three screens): three out of three times all screens dark; other windows still tile; combined with a rule of KiroTux Wayfire
  Premium (`(...) & !((app_id is "Alacritty"))`) both work.

### Files Modified
- `etc/skel/.config/wayfire.ini`

### Super + Ctrl + Shift + V: Virtual Machine Tweak Tool

- **What Changed:** Super + Ctrl + Shift + V opens the Virtual Machine Tweak Tool (Erik), next to G for the Gaming Tweak Tool, the same key on every Kiro
  desktop. With Virtual Machine Tweak Tool Premium installed it opens Premium.
- **Technical Details:** the key was free here. New users get it; existing users keep their own configuration.
- **Files Modified:** `wayfire.ini`, `keybindings.txt`, `CHANGELOG.md`

## 2026.12.25

### What Changed
- **The bar is readable with every wallpaper.** On a light desktop the volume, the system figures and the workspace numbers could be
  very pale on the white bar, and on a dark one some colours were too dim. The terminal colours and the window border get
  the same correction.

### Technical Details
- `set-theme.sh`: new `readable()` (awk) mixes a pywal colour with black (light background) or white (dark background) until its WCAG
  contrast with the background is 4.5, or 3.5 for `color8` (muted text). Colours that already reach it stay as they are.
  pywal16's own `--contrast` is not used: it measures against the picture's average colour, not the palette's background.

### Files Modified
- `etc/skel/.config/wayfire/scripts/set-theme.sh`

## 2026.12.21

### What Changed
- **Super+Ctrl+Space opens the Variety wallpaper selector**, the same key as on ohmychadwm, every X11 TWM
  and the full desktops (Erik: "should be on all wayland"). Alt+W no longer opens it: Super+Ctrl+Space is the
  only selector key now. Ctrl+Alt+W (fastfetch-tweak-tool) is unchanged.
- `binding_wall_selector = <super> <ctrl> KEY_SPACE`; the AZERTY line in `keyboard-from-installer.sh` that moved Alt+W to Alt+Z is gone (Space sits in the same place on every layout).

### Files Modified
- `etc/skel/.config/wayfire.ini`
- `etc/skel/.config/wayfire/keybindings.txt`
- `etc/skel/.config/wayfire/scripts/keyboard-from-installer.sh`

## 2026.12.20

### What Changed
- **Super+Ctrl+Shift+G opens the Gaming Tweak Tool.** The key runs `gaming-tweak-tool`; when the paid Premium is installed the same command opens Premium. It sits next to Super+Ctrl+S (kiro-keybindings) and is listed in the keybindings cheatsheet.

### Technical Details
- Added in the same syntax as the existing `kiro-keybindings` (Super+Ctrl+S) binding, directly after it; no existing Super+Ctrl+Shift+G binding was present. Cheatsheet line: `super + ctrl + shift + g  gaming-tweak-tool (Steam, GameMode, game tweaks)`.

### Files Modified
- `etc/skel/.config/wayfire.ini`, `etc/skel/.config/wayfire/keybindings.txt`

## 2026.12.08

### What Changed
- **Config folder created at login** when it is missing (a desktop installed after the user was made never got it from skel), through kiro-seed-config from kiro-system-files.
- Print and Super+Print work (bound to the Print key's real name, KEY_SYSRQ).
- Super+Ctrl+L opens the lock-screen wallpaper picker.

### Technical Details
- Promoted from the testing twin kiro-wayfire-nemesis (8f6cd57): its tested files copied in, not merged, so the twin's docs and package name stay there.
- Tested on the twin on picard and riker (logins as new and existing users, break test, ATT install test 2026-12-08).

### Files Modified
- `etc/skel/.config/wayfire.ini`
- `etc/skel/.config/wayfire/keybindings.txt`
- `usr/bin/kiro-wayfire-session`

## 2026.11.29

### What Changed
- **Kirotux Wayfire Premium now opens on the live ISO, next to the installer**, the same as the Hyprland and niri
  editions. Before, its Welcome page waited for the first login after install, so the live session showed only
  Calamares.

### Technical Details
- `[autostart] premium_welcome` no longer skips `/run/archiso/bootmnt`:
  `sh -c 'command -v kirotux-wayfire-premium >/dev/null && exec kirotux-wayfire-premium --first-login'`. This matches
  the other premium apps' `/etc/xdg/autostart` `--first-login` entry, which has no live check. The `--first-login`
  mark is written to the live user's home, which the install doesn't keep, so the installed system still gets its
  Welcome page once. The line stays outside kiro_final's `Live ISO only`…`calamares_polkit` strip range.

### Files Modified
- etc/skel/.config/wayfire.ini
- CHANGELOG.md

## 2026.11.19

### What Changed
- **Bar shows which workspaces have windows** (Erik: "show in the bar that there is an app open via coloring or
  underline of the number … only wayfire"): every workspace number with windows on it is brighter and underlined in
  the theme's accent colour; empty ones stay dim.
- **Hot corner on by default** (Erik: "should be on and we should be able to turn it off via our app"): pushing the
  pointer into the top-left corner for half a second opens expo, the overview of all workspaces and windows. Tapping
  SUPER still works. Kirotux Wayfire Premium turns it off or moves it (Mouse & Touchpad → Hot corner).
- **No IP address on the bar** (Erik: "remove the ip from the bar - keep code but remove it from bar"): on a wired
  connection the `network` module showed the IP address, which ends up in every screenshot and video. `network` is
  out of `modules-right`; its definition stays in the file, so adding the name back restores it.

### Technical Details
- The module is now `wayfire/workspaces#wf`: the `#wf` suffix gives the widget a `wf` class, so the rule in
  kiro-wayland-dotfiles' shared style.css (`#workspaces.wf button:not(.empty)`) styles this bar only. waybar 0.16's
  wayfire module marks a workspace without windows `.empty`. Checked on the QEMU install.
- `[expo] toggle = <super> | hotspot top-left 10x10 500`: wf-config activators take several triggers joined by `|`;
  the size is needed (`10 500` alone is ignored). wayfire reports it over IPC as `left-top`. Same line the premium
  app writes, checked live on wayfire 0.11 in a QEMU install. Only new installs get it (skel).
- Only the module list changed. Existing users keep their own `~/.config/waybar/config-wayfire.jsonc` copy.
- Checked on a QEMU wayfire install: waybar restarted (not SIGUSR2, which crashes waybar on wayfire), bar shows
  volume, CPU, memory, battery and tray.

### Files Modified
- etc/skel/.config/wayfire.ini
- etc/skel/.config/wayfire/keybindings.txt
- etc/skel/.config/waybar/config-wayfire.jsonc
- CHANGELOG.md

## 2026.11.16

### What Changed
- **First login opens Kirotux Wayfire Premium's Welcome page, once, when the premium app is installed.** wayfire
  does not run `/etc/xdg/autostart`, so the app's first-login entry needs a line here. Nothing happens without the
  app, on the live ISO, or after the first time (the app keeps its own mark).

### Technical Details
- `[autostart] premium_welcome = sh -c '[ -d /run/archiso/bootmnt ] || ! command -v kirotux-wayfire-premium
  >/dev/null || exec kirotux-wayfire-premium --first-login'`. New installs only (skel); existing users keep their
  wayfire.ini.

### Files Modified
- `etc/skel/.config/wayfire.ini`, `CHANGELOG.md`

## 2026.11.15

### What Changed
- The screen now turns off after 15 minutes idle, like XFCE. It never turned off before: the shared hypridle.conf
  called `wlr-randr --output '*' --off`, which wlr-randr 0.5 refuses ("unknown output *"). A key or mouse move wakes
  it, without a lock screen.

### Technical Details
- `wayfire.ini` `[idle]`: `dpms_timeout = 900` (was -1). wayfire's idle plugin does the screen-off itself, the same
  key the Kirotux Wayfire Premium Power page writes. The `wlr-randr` fallback is gone from kiro-wayland-dotfiles'
  hypridle.conf; hypridle on wayfire now only locks before sleep.
- Tested on picard (KiroTux wayfire, after `skell`): `wlr-randr --output '*' --off` = rc 1, screen stays on;
  `dpms_timeout = 20` set live = black at 20 s, then back to 900.
- Reaches new installs only (`/etc/skel`); existing installs get it with `skell`.

### Files Modified
- `etc/skel/.config/wayfire.ini`
- `CLAUDE.md`

## 2026.11.06

### What Changed
- **The app launchers use Surfn Kiro icons**: fuzzel and the rofi app drawer.

### Technical Details
- `fuzzel.ini` `icon-theme` and `app-drawer.sh` `-icon-theme` → Surfn-Kiro.

### Files Modified
- `etc/skel/.config/fuzzel/fuzzel.ini`
- `etc/skel/.config/wayfire/scripts/app-drawer.sh`
- `CHANGELOG.md`

## 2026.11.03

### What Changed
- Ctrl+Alt+H's `scripts/premium.sh` now hands over to `kiro-premium-hint wayfire` (kiro-wayland-dotfiles): the
  notification about the premium app is translated in 13 languages.

### Technical Details
- `premium.sh` stays as a one-line wrapper because existing `wayfire.ini` copies point `command_premium` at it;
  the logic and text now live once in kiro-wayland-dotfiles.

### Files Modified
- etc/skel/.config/wayfire/scripts/premium.sh

## 2026.11.01

### The waybar clock follows the system language

**What Changed.** The clock in the bar showed English day and month names ("Sun 01 Nov") on every system, whatever language was chosen. It now uses the system's date format, so a French system shows "dim. 01 nov.". Found in the KiroTux language test on a French and a Japanese install.

**Technical Details.** waybar formats the clock with C++ `std::format`, which ignores the locale for `%a`/`%b` unless the format carries the `L` flag: `{:%a %d %b  %H:%M}` → `{:L%a %d %b  %H:%M}`. waybar takes the language from `LC_TIME`, which Calamares writes from the region chosen at install. Tested live on a wayfire install: `L` + `LC_TIME=fr_FR.UTF-8` gave "dim. 01 nov.", either one alone stayed English. Only `/etc/skel` changes, so existing users keep their own `~/.config/waybar` (run `skell` or add the `L` by hand).

**Files Modified.** `etc/skel/.config/waybar/config-wayfire.jsonc`, `CHANGELOG.md`

## 2026.10.29

### What Changed
- **Waybar no longer disappears when the colours change.** Changing the wallpaper (Variety or Kirotux Wayfire Premium) runs pywal, and the bar used to crash and stay gone until you started `waybar` by hand. Super+Shift+R (reload) crashed it the same way; it now restarts the bar. Reported by a user, reproduced on a test box.
- **A Variety wallpaper now survives a re-login, colours included.** Login used to start from the shipped `kiro.jpg` every time. It now starts from the last wallpaper pywal themed from, and falls back to `kiro.jpg` when there is none.
- New installs only (skel). Existing users: copy `/etc/skel/.config/waybar/config-wayfire.jsonc` and `/etc/skel/.config/wayfire/scripts/set-theme.sh` to the same place under `~/.config/`, and copy the `wallpaper =` (`[autostart]`) and `command_reload =` lines from `/etc/skel/.config/wayfire.ini` into `~/.config/wayfire.ini`.

### Technical Details
- waybar 0.15.0 aborts on a SIGUSR2 reload while its `wayfire/workspaces` module holds the wayfire IPC (`Json::RuntimeError: Exceeded stackLimit in readValue()`). Without IPC the same reload works.
- `config-wayfire.jsonc` sets `"reload_style_on_change": true`, so waybar reloads its CSS when the `@import`ed `colors.css` changes. This was pixel-tested on the bar. `set-theme.sh` no longer signals waybar.
- `command_reload` kills waybar and starts it again instead of sending SIGUSR2.
- pywal records the wallpaper it themed from in `~/.cache/wal/wal`. With no argument, `set-theme.sh` and the `[autostart]` `wallpaper` line both read it. A Premium-saved wallpaper still writes its own explicit lines, and those win.
- kiro-variety-config's `set_wallpaper_kiro` now calls `set-theme.sh` on Wayfire.

### Files Modified
- `etc/skel/.config/waybar/config-wayfire.jsonc`
- `etc/skel/.config/wayfire.ini`
- `etc/skel/.config/wayfire/scripts/set-theme.sh`

## 2026.10.26

### What Changed
- **Workspace numbers on the bar:** waybar now shows workspaces 1 to 9. Click a number to switch, or press Super+1..9 as before; the current workspace is highlighted. The running-app icons next to them are gone. New installs only (skel). Existing users: copy `/etc/skel/.config/waybar/config-wayfire.jsonc` to `~/.config/waybar/` and restart waybar.

### Technical Details
- Uses waybar's native `wayfire/workspaces` module (waybar 0.13+), which talks wayfire IPC: the `ipc` and `ipc-rules` plugins are already loaded. The existing `#workspaces` styling in the shared waybar `style.css` covers it.
- `wlr/taskbar` removed: it showed no icons on wayfire, because the `foreign-toplevel` plugin isn't loaded ("Failed to register as toplevel manager").
- Bar height 24 → 26, the minimum waybar needs with the new module (removes the height warning).
- Tested live on a test box (wayfire 0.11, waybar 0.15).

### Files Modified
- `etc/skel/.config/waybar/config-wayfire.jsonc`
- `CLAUDE.md`

## 2026.10.24

### What Changed
- **New keybindings from ohmychadwm, where the key was free:** Super+K keybindings cheatsheet, Super+Shift+F file manager, Super+Shift+B browser (Firefox), Super+Shift+M Spotify, Super+Ctrl+Shift+A AI agent (`claude` in Alacritty), Super+Ctrl+A volume control, Super+Ctrl+L lock screen (hyprlock), the mic-mute key and Alt+volume keys for 1% steps (`wpctl`). Super+Shift+N stays minimize. New installs only (skel). Existing users: copy the new and changed `binding_*`/`command_*` lines in `[command]` from `/etc/skel/.config/wayfire.ini` into `~/.config/wayfire.ini`.

### Technical Details
- Keys for commands that already existed are added as `|` alternatives on their existing binding (`binding_files`, `binding_volume`, `binding_keybindings`, `binding_firefox`), the way `binding_terminal` already carries four chords. New commands get their own `binding_*` + `command_*` pair (`spotify`, `ai_agent`, `lock`, `volume_up_fine`/`volume_down_fine`, `micmute`).
- Lock runs `loginctl lock-session`, so it goes through hypridle's `lock_cmd` (hyprlock) and honours a Kirotux Wayfire Premium `hypridle.conf`.
- wayfire binds by keycode, so `keyboard-from-installer.sh` (`azerty_binds`) now also moves the three new A/M chords for Belgian/French layouts: Super+Ctrl+A and Super+Ctrl+Shift+A to `KEY_Q`, Super+Shift+M to `KEY_SEMICOLON` (same mapping as Ctrl+Alt+M). It still matches exact default lines only, so a user's own edits are never touched.
- `keybindings.txt` updated in the same commit; duplicate-chord scan adds no new duplicates, on the US/BE skel and on a simulated Belgian first login.
- Tested on the RTX 2060 test box (fresh KiroTux Wayfire v26.10.23, Belgian layout) with real key presses: all 10 keys work.

### Files Modified
- `etc/skel/.config/wayfire.ini`
- `etc/skel/.config/wayfire/keybindings.txt`
- `etc/skel/.config/wayfire/scripts/keyboard-from-installer.sh`
- `CHANGELOG.md`

## 2026.10.23

### What Changed
- **Light style works on the whole desktop.** Picking Light (in Kirotux Wayfire Premium, or a light GTK theme) changed only the GTK apps: waybar, mako, the window borders and Alacritty stayed dark, because pywal always made a dark palette. `set-theme.sh` now makes a light palette when the desktop is set to light, at every login and every recolour. New installs only; existing users copy `~/.config/wayfire/scripts/set-theme.sh` from `/etc/skel` (or run `skell`).
- **Alt+N recolours too, like the DMS and noctalia editions.** Alt+N/P/T/F (and Alt+Right/Left) only changed the wallpaper; the colours followed only with Alt+Shift. Now both recolour waybar, mako, the window borders and Alacritty about 3 seconds after the new wallpaper, as on the other KiroTux editions, where the shell recolours from every wallpaper. New installs only; existing users copy the four `command_wall_next/prev/trash/fav` lines from `/etc/skel/.config/wayfire.ini` (or run `skell`).
- **Blur on/off for a window works.** Super+Alt+B never did anything. Blur is now switched per window with **Super+Alt + middle-click** on the window. New installs only; existing users change the `[blur]` `toggle` line in `~/.config/wayfire.ini` (or run `skell`).

### Technical Details
- `set-theme.sh` reads `org.gnome.desktop.interface color-scheme` and `gtk-theme` with gsettings and adds pywal's `-l` (light colorscheme) when the scheme is `prefer-light`, or `default` with a GTK theme that is not a `-dark` one. The shipped `adw-gtk3-dark` / `prefer-dark` stays dark. Tested on riker (RTX 2060): light gives background `#f3f3f2`/`#f5f7f8`, dark back to `#253c4b`, mako and waybar follow.
- `wayfire.ini`: `command_wall_next/prev/trash/fav` run the same `sh -c 'variety --…; sleep 3; set-theme.sh "$(variety --get)"'` as their `_recolor` twins; keybindings.txt says "+ pywal recolor" for them. Tested on riker with real key presses (uinput): every Alt+N gave a new wallpaper with a new Alacritty palette and waybar colours.
- wayfire 0.11's blur `toggle` is a `type="button"` option ("toggle blurring for a specific window", the one under the pointer), so `<super> <alt> KEY_B` was ignored since the first config (f84defe). Now `<super> <alt> BTN_MIDDLE`, free in wayfire.ini and next to Super+Alt + scroll (window opacity); keybindings.txt follows. Tested on riker (RTX 2060). Same box: cube and expo run without stutter on NVIDIA.
- Upstream quirk (wayfire v0.11.0 `plugins/blur/blur.cpp`): the toggle adds and removes the blur node correctly, but adding it back doesn't redraw the window, so blur reappears only once the window redraws (type in it or move it). Turning it off shows at once. Reported upstream: https://github.com/WayfireWM/wayfire/issues/3182.

### Files Modified
- `etc/skel/.config/wayfire/scripts/set-theme.sh`
- `etc/skel/.config/wayfire.ini`, `etc/skel/.config/wayfire/keybindings.txt`

## 2026.10.22

### What Changed
- **The Alt+Shift keys work: layouts switch with both Ctrl keys now.** `xkb_options` had `grp:alt_shift_toggle`, so
  Alt+Shift switched the keyboard layout before wayfire saw the keys, and every Alt+Shift binding fell through to
  plain Alt: Alt+Shift+N changed the wallpaper (Alt+N) but never recoloured. The layout toggle is
  `grp:ctrls_toggle` (left + right Ctrl together). New installs get it. Existing users: change `grp:alt_shift_toggle`
  to `grp:ctrls_toggle` in `~/.config/wayfire.ini` (or copy the new `keyboard-from-installer.sh` from `/etc/skel`,
  which swaps the untouched line at login); the login scripts run from the user's own copy, which an update leaves alone.
- **keybindings.txt checked against wayfire.ini**: the layout switch is listed; the cube keys are Ctrl+Alt+Left/Right
  (+ Ctrl+Alt+left-click), not Super+Ctrl+Alt; Ctrl+Alt+S is the Fish tweak tool; added Alt+F4, Super+Shift+Tab,
  Super+Ctrl+Shift+O, and window rotation (Super+Ctrl+right-click, Super+Ctrl+R). Every row parses for the premium
  app's Keys page (two spaces between key and description).
- **Variety + recolour works on every wallpaper, with the right colours.** Two more fixes, found on two real machines:
  - The theme now uses **pywal16** (`python-pywal16`), the maintained fork of pywal. The old pywal 3.3 (archived
    upstream) gave up on flat wallpapers with few colours and then nothing was recoloured (about 1 in 25 Variety
    wallpapers). pywal16 recoloured all 40 test wallpapers and the failing one; `set-theme.sh` is unchanged.
  - Alt+Shift+N, Alt+Shift+P, Alt+Shift+T and Alt+Shift+F wait 3 seconds instead of 1 before asking Variety for the
    new wallpaper: after 1 second Variety could still report the previous one, so the colours lagged one wallpaper
    behind. New installs only; existing users can change `sleep 1` to `sleep 3` in their `~/.config/wayfire.ini`.
- **The terminal follows the wallpaper's colours too.** pywal recoloured waybar, mako and the borders, but Alacritty
  kept its built-in colours: pywal 3.3 has no Alacritty template and the edition ships no Alacritty config.
  `set-theme.sh` now writes the palette to `~/.cache/wal/colors-alacritty.toml`, and when you have no
  `~/.config/alacritty/alacritty.toml` it creates a small one that imports it. Alacritty reloads by itself, so open
  terminals change with Alt+Shift+N and at login. An existing `alacritty.toml` (yours or kiro-dot-files') is left
  alone. Tested on the QEMU install: the palette is rewritten on Alt+Shift+N and imported.
- **Own session "Kiro Wayfire" with the Qt variables.** Qt apps now get `QT_QPA_PLATFORMTHEME=gtk3` (tray icons, file
  dialogs) and `QT_STYLE_OVERRIDE=kvantum` (the KvGnomeDark look), like every other edition. wayfire.ini can't set
  environment variables, so a small wrapper, `kiro-wayfire-session`, exports them and starts wayfire with the same
  `~/.config/wayfire.ini`. Upstream's plain "Wayfire" entry is hidden at the login screen, and a user whose last
  session was the plain one is moved to "Kiro Wayfire" on update, so nobody lands in another session.
- **nwg-drawer dropped**: the app grid is rofi Kiro-Grid since today, so the dependency and its skel folder go
  (−41 MiB on the ISO). Existing users keep their old `~/.config/nwg-drawer/`, unused.
- **Ready for the KiroTux Wayfire ISO**: the fixes the other KiroTux editions got while becoming a product.
- **The keyboard layout follows the installer.** `xkb_layout = us,be` was fixed, so a user who picked German in
  Calamares still typed US/Belgian. At login a new script puts the installer's layout (and variant) from
  `/etc/vconsole.conf` into the user's `wayfire.ini`, the same way the niri editions do. A layout the user changed
  is left alone; the live ISO is unchanged.
- **Ctrl+Alt+H opens Kirotux Wayfire Premium** when it is installed; otherwise a notification with a **Get KiroTux**
  button that opens the KiroTux page. The key did nothing before.
- **Super+E and Super+F2 open Sublime Text** (`subl`); they started `code`, which the KiroTux ISOs don't ship.
- Qt apps get the KvGnomeDark Kvantum theme: the session runs `kiro-kvantum-default` at start.
- btop (Ctrl+Alt+End) is slightly transparent, like the terminal.
- `import-gsettings.sh` (every login) keeps a **Light** choice instead of forcing dark, and copies the cursor size
  into gsettings. Its header comment said "Hyprland session" (copied from kiro-hyprland); it says wayfire now.
- wayfire's `ipc` and `ipc-rules` plugins are on, for the premium app.
- pywal (`set-theme.sh`) leaves the window border and background colours in `wayfire.ini` alone once the premium
  app has saved a look, so its choice survives the next login.
- `keybindings.txt`: header line, Ctrl+Alt+H, editor rows.
- **New app grid.** The apps icon top-left in waybar now opens a sleek centered grid: 5 big icons with their
  names per row on a dark glass card, search on top (rofi with the new `Kiro-Grid` theme from kiro-rofi-themes).
  It replaces nwg-drawer there. Click the icon again to close it; fuzzel stays on Super+D.
- These are new installs only: existing users keep their `~/.config` copy.
- **Mouse fixed in a QEMU VM.** The pointer was drawn away from where clicks landed, so the Calamares buttons
  could not be clicked. In a VM the wayfire session now uses a software cursor (`WLR_NO_HARDWARE_CURSORS=1`,
  which the Hyprland editions already set). Real hardware is unchanged. This one reaches existing installs too.

### Technical Details
- Alt+Shift: proven on a bare-metal install by a uinput key press (Alt, Shift, N). With the toggle, only
  `variety --next` (the Alt+N command) started; with `xkb_options = compose:caps`, the `sh -c … set-theme.sh` command
  did. `keyboard-from-installer.sh` gains `layout_switch_keys`, which swaps the exact shipped line for the
  `grp:ctrls_toggle` one (idempotent, a second run changes nothing; checked). Super+Space is taken (drun), so
  `grp:win_space_toggle` was not an option. The premium app's live test ran the command string directly, so it
  never saw this; the other Kiro Wayland editions ship the same `grp:alt_shift_toggle` and are not checked yet.
- pywal 3.3's imagemagick backend needs 16 distinct colours and exits 1 when it can't find them; `set-theme.sh` runs
  under `set -e`, so it stopped before waybar, Alacritty and the borders. The package's dependency moves to
  `python-pywal16` (built from its AUR recipe into nemesis_repo). It
  `provides`/`conflicts` `python-pywal`, so an update replaces the old package. Tested on two bare-metal installs
  (RTX 2060 + HD 630, and HD 630): 0 of 20 random Variety wallpapers failed on each, open Alacritty windows recolour
  live (fastfetch output included). The `sleep 3` was checked on both: with `sleep 1` one box still got the old
  wallpaper from `variety --get`.
- `keyboard-from-installer.sh` only replaces the untouched line `xkb_layout = us,be` and adds `xkb_variant` when
  the installer set one; no stamp, so it works again after `skell`. Tested on a copy with `XKBLAYOUT="de"` +
  `XKBVARIANT="nodeadkeys"`, and a second run changes nothing.
- It runs in the same autostart entry as `set-theme.sh`, before it: both rewrite `wayfire.ini`, and two writers
  at once could lose one edit.
- Ctrl+Alt+H calls `scripts/premium.sh` instead of an inline `sh -c`, because of the quoting in a `.ini` value.
- The premium app's record file is `~/.config/wayfire/kirotux-appearance.ini`, an INI of the keys the app owns.
  `set-theme.sh` skips only those keys (e.g. `active_color`), so pywal keeps theming every colour the user didn't
  set in the app; `keyboard-from-installer.sh` stops when `xkb_layout` is listed, so a `us,be` picked in the app is
  never taken for the shipped default.
- hypridle starts with `-c ~/.config/kirotux-wayfire-premium/hypridle.conf` when the premium app saved its own
  timeouts; otherwise the shared `hypridle.conf` from kiro-wayland-dotfiles, untouched.
- **wlsunset** moves from optdepends to depends: the premium app's Night light page drives it.
- **Fisheye removed** (the `[fisheye]` section, Super+Ctrl+F in `keybindings.txt`, and the `wayfire-plugins-extra`
  optdepend). wayfire 0.11 moved fisheye out of core into `wayfire-plugins-extra`, and chaotic-aur/cachyos still
  carry its 0.10 build, which doesn't load on 0.11, so the key did nothing.
- **pywal theming never ran**: `set-theme.sh` was committed without the executable bit (mode 644 since June), so
  the `[autostart] theme` line and the Variety Alt+Shift keys could not start it, and colours stayed Tokyo Night
  (found on a QEMU install: no `~/.cache/wal`). The file is executable now (git mode 100755); new installs only.
  Once it ran, it stopped right after `wal`: it runs under `set -u` and sources pywal's `colors.sh`, which reads the
  unset `$FZF_DEFAULT_OPTS`. It now sources that file with `set +u`, and calls `wal -e` (no xrdb/GTK reload: there is
  no X display). Checked on the QEMU install: borders, waybar and mako took the wallpaper's colours.
- **Super+Q closes the window on AZERTY keyboards too.** wayfire binds keys by position (keycode), not by letter, and
  has no option to change that (Hyprland has `resolve_binds_by_sym`, niri binds by letter), so on a Belgian install
  Super+Q sat on the key labelled A. When the first layout is `be` or `fr`, `keyboard-from-installer.sh` now moves the
  shipped bindings on those letters to the AZERTY positions at login: close window (Super+Q, Super+Shift+Q), always
  on top (Super+Shift+A), the Variety selector (Alt+W) and the USB writer (Ctrl+Alt+M). Bindings that already list
  both keys (Ctrl+Alt+A/Q, Ctrl+Alt+W/Z) stay. Only untouched shipped lines change, so a second run does nothing.
  Tested on copies (be, fr, us, already-`be` home) and on the QEMU install: wayfire loaded `<super> KEY_A`.
- Not ported: `QT_QPA_PLATFORMTHEME` / `QT_STYLE_OVERRIDE`. wayfire has no environment setting in `wayfire.ini`
  and this edition uses wayfire's own session, so there is no wrapper to export them from.
- The cursor fix is `etc/profile.d/kiro-wayfire-vm-cursor.sh`: SDDM's `wayland-session` sources `/etc/profile`
  before it starts wayfire, for every login shell including fish. It exports the variable only when
  `XDG_SESSION_DESKTOP` starts with `Wayfire` and `systemd-detect-virt -q` succeeds, so other sessions are left
  alone. The X screen matched the 1280x800 output, so this was not the niri stale-X-screen click bug. Tested live
  in the QEMU virtio-gpu (virgl) VM: wayfire's environment has the variable and the Calamares buttons click.
- App grid: `app-drawer.sh` runs `rofi -show drun -theme Kiro-Grid -icon-theme Surfn` (rewritten to the Kiro
  bash template); if rofi is already open it closes it, so the waybar icon toggles. rofi 2.0 in `[extra]` is native
  Wayland (it replaced `rofi-wayland`), so no package is added. The theme is adi1090x launcher type-3 style-1
  with its colours inlined and the card at 85% opacity, so it reads without blur. `[blur] blur_by_default` now
  also matches `app_id contains "rofi"` for the frosted look (`contains` covers however wayfire names the
  layer-shell surface). Escape and the toggle's pkill end rofi with a non-zero code, so the call is `|| true`.
  Tested live in the installed Wayfire QEMU VM: the grid opens as a native Wayland window (grim screenshot),
  the second click closes it, and the script exits 0.

### Files Modified
- `etc/skel/.config/wayfire.ini`
- `etc/skel/.config/wayfire/keybindings.txt`
- `etc/skel/.config/wayfire/scripts/import-gsettings.sh`
- `etc/skel/.config/wayfire/scripts/set-theme.sh`
- `etc/skel/.config/wayfire/scripts/keyboard-from-installer.sh` (new)
- `etc/skel/.config/wayfire/scripts/premium.sh` (new)
- `etc/profile.d/kiro-wayfire-vm-cursor.sh` (new)
- `etc/skel/.config/wayfire/scripts/app-drawer.sh` (nwg-drawer → rofi Kiro-Grid)
- `etc/skel/.config/waybar/config-wayfire.jsonc` (comment)
- `CLAUDE.md`
- `KIRO-PKG-BUILD-APPS/kiro-wayfire/PKGBUILD` (wlsunset depends, plugins-extra optdepend dropped)

## 2026.10.10

### What Changed
- Source repo moved from `~/KIROTUX/kiro-wayfire` to `~/KIRO/kiro-wayfire` and its recipe to `~/KIRO-PKG-BUILD-APPS/kiro-wayfire`: ATT installs it from nemesis_repo, so it is a Kiro package, not KiroTux-only. Paths and links in the docs follow. The package itself is unchanged.

### Files Modified
- `CLAUDE.md`, `CHANGELOG.md`

## 2026.09.05

### What Changed
- **Print now leaves a file behind.** The screenshot binds ran `grim … | wl-copy`, which put the
  image on the clipboard and nowhere else — no file, no notification, so the key looked dead next to
  chadwm's scrot bind that writes into `~/Pictures`. Both binds now call the shared
  `kiro-screenshot region` / `kiro-screenshot screen`, which saves a timestamped PNG in
  `~/Pictures/Screenshots`, still copies to the clipboard, and notifies with a thumbnail.

### Technical Details
- The helper is `/usr/bin/kiro-screenshot`, shipped by `kiro-wayland-dotfiles` — already a dependency
  of this package. The same clipboard-only line had been copy-pasted into twelve editions, so it now
  lives in exactly one place instead of being fixed twelve times.
- `wayfire.ini`: `command_screenshot_region = kiro-screenshot region`; the key bindings themselves
  (`binding_screenshot_region = KEY_PRINT`) are unchanged.
- **Build `kiro-wayland-dotfiles` first**: it provides the binary this edition's binds call.

### Files Modified
- `etc/skel/.config/wayfire.ini`
- `etc/skel/.config/wayfire/keybindings.txt`

## 2026.07.07

### Keyboard: US default + Alt+Shift layout toggle

**What Changed**
- Flipped the layout order `be,us` → **`us,be`**: US QWERTY is now the default at login, Belgian AZERTY the secondary layout.
- Added **`grp:alt_shift_toggle`** to the xkb options (now `grp:alt_shift_toggle,compose:caps`) so **Alt+Shift** switches `us`↔`be`. Before, the second layout was loaded but had no switch key — unreachable.

**Technical Details**
- `grp:alt_shift_toggle` matches the CachyOS Calamares reference (`keyboard/Config.cpp` defaults the group switcher to it when a second layout exists). `compose:caps` (Caps = Compose) unchanged. `[input] xkb_layout` / `xkb_options` in `wayfire.ini`.

**Files Modified**
- `etc/skel/.config/wayfire.ini`

## 2026.07.02

### What Changed
- **Moved `/etc/dconf/profile/user` + `/etc/dconf/db/local.d/00-kiro.conf` to
  `kiro-wayland-dotfiles`.** All 9 Kiro Wayland editions had shipped identical copies of these
  files, which conflicted in pacman whenever two editions were installed on the same machine.
  Settings unchanged — now owned once in the shared package (already a dependency here).

### Files Modified
- `etc/dconf/` (removed, moved to `kiro-wayland-dotfiles`)

## 2026.07.01

### What Changed
- **Added Variety wallpaper-rotator autostart + keybinds.** `variety` (configured by
  `kiro-variety-config`) now autostarts alongside the existing static `swaybg` wallpaper. Ported
  the ohmychadwm `keybindings.txt` scheme (alt+N/P/T/F/arrows/Up/Down/W): next/previous/trash/
  favorite/pause/resume/selector, plus alt+shift+N/P/T/F/U combos that also trigger this edition's
  `set-theme.sh` pywal recolor (waybar/mako/`wayfire.ini` colour lines — live-reloaded since
  wayfire watches its own config file). `variety` + `kiro-variety-config` added to `depends=()`.
- **Swapped `rofi -show drun` for fuzzel (SUPER+D/Space/F11/F12) + added an nwg-drawer app-grid
  icon to waybar.** Found via community precedent across independent niri/sway/river rices in
  `~/Public` — fuzzel is Wayland-native (`wlr-layer-shell`), themeable, and works on niri despite
  targeting "wlroots" compositors by description. Evaluated live on picard (real-metal) before
  committing: theme, sizing, and the waybar icon were all tuned interactively on a running wayfire
  session first. `rofi` stays for `SUPER+SHIFT+D` (run mode) and the theme selector — no
  fuzzel/nwg-drawer equivalent for those. `fuzzel` + `nwg-drawer` added to `depends=()`.

### Technical Details
- Verified no existing `<alt>` binds collided with the new letters/arrows before adding (`KEY_N`/
  `KEY_P`/`KEY_T`/`KEY_F`/`KEY_W`/arrows were only bound with `<super>`, `<super><ctrl>`, or
  `<ctrl><alt>`, all different chords).
- The waybar launcher icon runs `~/.config/wayfire/scripts/app-drawer.sh`, not a raw `nwg-drawer`
  command — nwg-drawer's `-ml/-mr/-mt/-mb` margins are pixel values, so a fixed number only looks
  right at the resolution it was tuned on. The script parses `wlr-randr`'s current mode and
  computes margins as 20%/15% of width/height, reproducing the exact pixel values tuned live on a
  1920x1080 display (384/162) while scaling correctly on any other resolution.
- `drawer.css`: `window { padding: ... }` is silently ignored by GTK3 (nwg-drawer's content sits
  in an unnamed inner box, no `#id` to target) — used `window > box` instead.

### Files Modified
- [etc/skel/.config/wayfire.ini](etc/skel/.config/wayfire.ini)
- [etc/skel/.config/wayfire/keybindings.txt](etc/skel/.config/wayfire/keybindings.txt)
- [etc/skel/.config/wayfire/scripts/app-drawer.sh](etc/skel/.config/wayfire/scripts/app-drawer.sh) (new)
- [etc/skel/.config/waybar/config-wayfire.jsonc](etc/skel/.config/waybar/config-wayfire.jsonc)
- [etc/skel/.config/fuzzel/fuzzel.ini](etc/skel/.config/fuzzel/fuzzel.ini) (new)
- [etc/skel/.config/nwg-drawer/drawer.css](etc/skel/.config/nwg-drawer/drawer.css) (new)
- [CLAUDE.md](CLAUDE.md)
- [../KIROTUX-PKG-BUILD/kiro-wayfire/PKGBUILD](../KIROTUX-PKG-BUILD/kiro-wayfire/PKGBUILD)

## 2026.06.30

### What Changed
- **Moved shared dotfiles into the new `kiro-wayland-dotfiles` base** — mako, hyprlock/hypridle,
  and the waybar `colors.css`/`style.css` now come from that package (resolves the cross-edition
  file conflict, e.g. kiro-hyprland ↔ kiro-river both owning `~/.config/mako/config`). This edition
  now ships only its `waybar/config-<wm>.jsonc` and launches `waybar -c` against it.
- **Initial config package** for the Kiro wayfire edition — the 3D-effects member of the KIROTUX
  Wayland line. wayfire (wlroots) compositor with the same waybar + mako + swaybg shell as
  kiro-hyprland, so the look and feel match the Hyprland edition.
- **Fixed waybar appearing ~25s late at login** — the `[autostart]` panel entry now launches
  `env GTK_A11Y=none waybar`, skipping the at-spi accessibility bus that stalled the GTK bar before
  it painted (same fix applied across the Wayland line; first found on kiro-river).
- **pywal theming.** One wallpaper drives every colour: `set-theme.sh` runs pywal at login and
  fans the palette out to waybar, mako, and the wayfire window borders, then live-reloads each.
- **3D effects as the signature**, at zero package cost — cube/expo/wobbly/wrot/zoom/fisheye/
  invert are core wayfire plugins. The cube is a deliberate showcase (Ctrl+Alt+drag), not the
  everyday switcher (that is `vswitch`, Super+1..9).

### Technical Details
- `etc/skel/.config/wayfire.ini` — single-file wayfire config modelled on the CachyOS and
  Archcraft references. Kiro's SUPER-based keybinds blended onto wayfire's plugin + `[command]`
  model: app launchers (CTRL+ALT + SUPER+F1..F12) in `[command]`; window management in
  `simple-tile`/`grid`/`vswitch`/`wm-actions`. `kiro-keybindings` on SUPER+CTRL+S. Layout `be,us`,
  Kiro-blue borders, blur on, transparent terminal via a window-rule.
- **Shell ported from kiro-hyprland** — `waybar/config.jsonc` keeps the same layout but uses
  `wlr/taskbar` in place of the Hyprland-only workspace module (wayfire has no native waybar
  workspace module; workspaces are driven by the expo overview + Super+1..9). `mako/config` and
  `style.css` carry Tokyo Night defaults, overwritten at login by pywal.
- **Lock pipeline** = hyprlock + hypridle (both wlroots-compatible via ext-session-lock /
  ext-idle-notify), reusing kiro-hyprland's `hyprlock.conf` + the betterlockscreen blur cache.
- `set-theme.sh` (pywal) — regenerates `waybar/colors.css`, rewrites the mako colour lines and the
  `wayfire.ini` border/background colours (hex→float), then SIGUSR2-reloads waybar + `makoctl
  reload` (wayfire auto-reloads its config on save).
- Everything from `extra` — **nothing built into `nemesis_repo`**. `wayfire-plugins-extra` is a
  free optdepend from chaotic-aur/cachyos; pixdecor (rounded corners) deliberately skipped for v1.

### Files
- `etc/skel/.config/wayfire.ini`
- `etc/skel/.config/waybar/{config.jsonc,style.css,colors.css}`
- `etc/skel/.config/mako/config`
- `etc/skel/.config/wayfire/{keybindings.txt,bg/kiro.jpg,scripts/set-theme.sh,scripts/import-gsettings.sh}`
- `etc/skel/.config/hypr/{hyprlock.conf,hypridle.conf}`
- `README.md`, `CLAUDE.md`, `up.sh`, `setup.sh`, `.gitignore`, `kiro.jpg`

### Not yet verified
- `wayfire.ini` not validated on a real wayfire boot (wayfire not installed on the build box) —
  verify on a real wayfire session before/at first ISO test, same caveat niri carried.
- `kiro-keybindings` / `/kiro-create-keybindings` still need **wayfire** added to their
  WM-detection table (known gap, same one Hyprland and niri hit).
