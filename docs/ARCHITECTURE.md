# VelaOS Architecture

VelaOS is a thin, opinionated layer on Debian 13 "trixie" (kernel 6.12 LTS,
systemd 257). We do not fork Debian. We pick packages, ship configs, and add
small glue where it helps. Security updates come straight from Debian.

## Base system

- **Debian 13 (trixie), amd64.** Stable, boring, well supported. 64-bit only,
  matching Debian 13 itself.
- **Kernel 6.12 LTS** from Debian, with `firmware-linux` and common Wi-Fi
  firmware so old laptops get working wireless out of the box.
- **systemd** for services, **NetworkManager** for Wi-Fi/Ethernet/VPN,
  **PipeWire + WirePlumber** for audio (with Bluetooth headset support).
- **zram** swap by default: on a 2-4 GB machine compressed RAM swap feels
  much better than hitting a slow disk.

## Wayland session

Compositor choice: **labwc**.

Why labwc and not GNOME/KDE/Hyprland?

- It is a small wlroots-based stacking compositor, close in spirit to Openbox,
  so windows behave the way normal people expect.
- It is in Debian 13, actively maintained, and already used as the default
  Wayland compositor by Raspberry Pi OS and BunsenLabs — proven on weak GPUs.
- GNOME 48 and Plasma 6 are great but heavier; Hyprland is not in Debian 13
  and moves too fast for a stable base. labwc keeps idle RAM low, which is
  the whole point on an old laptop.
- XWayland is enabled so older X11 apps still run.

Session components:

| Job | Tool | Notes |
|---|---|---|
| Compositor | labwc | Stacking windows, workspaces, keybinds |
| Dock / panel | Waybar | Glassy translucent bar, taskbar, tray, clock |
| App launcher | fuzzel | Fast, keyboard friendly, fuzzy search |
| Wallpaper | swaybg | One image per output, no daemon weight |
| Notifications | mako | Small, scriptable, do-not-disturb |
| Lock screen | swaylock | With idle timeout via swayidle |
| Screenshots | grim + slurp | Wayland-native |
| Clipboard | wl-clipboard + cliphist | History in the launcher |
| Portals | xdg-desktop-portal-wlr | Screen share, file picker |
| Login | greetd + gtkgreet | Lightweight, no big display manager |
| Settings | Vela Settings (planned) | Until then: nwg-look (theme), wdisplays (display), pavucontrol (sound), nm-connection-editor (network), blueman (Bluetooth) |

The glassy look comes from Waybar/fuzzel CSS (translucent backgrounds,
rounded corners) plus labwc window decorations and a matching GTK theme.
Blur is intentionally faked with translucency + shadow, because real blur on
an old integrated GPU costs battery and frames.

## Default apps

Everyday defaults, all from Debian unless noted:

- Browser: Firefox ESR (Debian) — Chromium available in the installer
- Files: Thunar, Terminal: foot, Editor: Mousepad / gedit-class simple editor
- Media: mpv + Celluloid-style frontend, Image viewer: eog / loupe-class
- Office: LibreOffice Writer/Calc/Impress (optional at install on small disks)
- Software: GNOME Software with Flatpak backend, or a simple app centre

## App compatibility

1. **Debian packages** for the system and most apps.
2. **Flatpak + Flathub** preconfigured for newer desktop apps (browsers,
   chat, creative tools) without breaking the stable base.
3. **XWayland** for legacy X11 apps.
4. AppImage support via FUSE, documented but not pushed.

## Gaming

- **Mesa** drivers with Vulkan (Intel/AMD out of the box; NVIDIA via Debian
  non-free driver packages, documented per-card).
- **GameMode** for CPU governor / priority tweaks while playing.
- **MangoHud** for an FPS overlay when you want one.
- **Steam + Proton**: enable 32-bit multiarch, install Steam from Debian
  non-free or Flatpak; Proton handles most Windows games. On truly old
  laptops, expect indie/2D titles — we say so plainly instead of promising
  AAA performance from a 2014 iGPU.
- Controllers: `steam-devices` udev rules, Bluetooth gamepads via BlueZ.

## Performance rules we hold ourselves to

- Idle session target under ~600 MB RAM on a fresh boot.
- No indexing daemons, no telemetry, no background "AI" services.
- Animations short and disable-able; reduced-motion setting respected.
- Everything autostarted must justify itself in this document.
