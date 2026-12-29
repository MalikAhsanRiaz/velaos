# VelaOS

A lightweight Linux desktop that makes an old laptop feel new again — and still
looks polished on a newer one.

VelaOS is built on **Debian 13 "trixie"** with a **Wayland** session: a glassy
dock, a simple app launcher, clean settings, nice wallpapers, and sensible
defaults so you can just start using it. No bloat, no account, no ads.

![VelaOS desktop concept mockup](assets/screenshots/desktop-mockup.png)

> The image above is a concept mockup of the intended look, not a screenshot
> of a running system. Real screenshots will replace it once the first ISO
> boots on hardware.

## Why VelaOS?

- **Fast on old hardware.** Target: comfortable on 2 GB RAM, happy on 4 GB.
  The session is a small Wayland compositor plus a dock and launcher — not a
  full heavyweight desktop environment.
- **Modern, glassy look.** Translucent dock and panels, soft shadows, rounded
  corners, curated wallpapers. Pretty without eating your GPU.
- **Wayland by default.** Smooth scrolling, per-display scaling, and better
  isolation between apps than X11. XWayland is included for older apps.
- **Apps just work.** Debian packages, Flatpak for newer desktop apps, and
  sensible defaults: browser, files, terminal, media, office basics.
- **Gaming ready.** Mesa + Vulkan, GameMode and MangoHud available, Steam /
  Proton notes in the docs. Old laptop for indie games, newer PC for more.
- **Open source.** Everything here is free to use, study, and remix.

## System requirements

| | Minimum | Recommended |
|---|---|---|
| CPU | 64-bit dual-core (2012+) | Quad-core |
| RAM | 2 GB | 4 GB+ |
| Storage | 16 GB | 32 GB SSD |
| GPU | Any with basic 3D | Vulkan-capable for gaming |
| Display | 1024x768 | 1920x1080 |

Debian 13 is 64-bit only for x86, so very old 32-bit-only machines are not
supported. If your laptop is from roughly 2012 or later, you are probably fine.

## Status — please read this first

VelaOS is currently a **buildable project and blueprint**, not a finished
distro with a downloadable ISO. What exists today:

- Architecture and design docs ([docs/ARCHITECTURE.md](docs/ARCHITECTURE.md))
- Example session configs (compositor, dock, launcher) in `config/`
- A package list and a live-build script outline in `build/`
- Wallpapers and a desktop concept mockup in `assets/`

What does not exist yet: a tested bootable ISO, an installer image, and
hardware testing. The roadmap below is honest about that order.

## Try it / build it

On an existing Debian 13 install you can try the session pieces:

```bash
sudo apt install labwc waybar fuzzel swaybg mako-notifier swaylock swayidle wlogout wlopm foot thunar lxpolkit network-manager-gnome arc-theme papirus-icon-theme fonts-inter
cp -r config/labwc config/waybar config/fuzzel config/mako config/foot config/gtk-3.0 ~/.config/
cp config/mimeapps.list ~/.config/
mkdir -p ~/.local/share/backgrounds && cp assets/wallpapers/*.png ~/.local/share/backgrounds/
```

To build an ISO (needs a Debian 13 host, root, and patience):

```bash
sudo apt install live-build debootstrap
./build/build-iso.sh
```

See [docs/INSTALL.md](docs/INSTALL.md) for the full walkthrough, including
tips for old laptops (SSD swap, RAM, Wi-Fi firmware).

## Screenshots

Concept mockup above; wallpapers live in `assets/wallpapers/`. Real
screenshots land here after the first hardware boot.

## Roadmap

1. Bootable live ISO from `build/build-iso.sh`, tested in a VM
2. Installer (Calamares) with a friendly first-run setup
3. Vela Settings app (display, wallpaper, dock, defaults in one place)
4. Hardware test matrix: ThinkPad, Dell, HP laptops from 2012-2020
5. Signed releases and a download page

## License

MIT — see [LICENSE](LICENSE). Debian and all included software keep their
own licenses.
