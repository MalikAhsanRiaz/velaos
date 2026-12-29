#!/usr/bin/env bash
# VelaOS ISO build using Debian live-build.
# Status: documented starting point, NOT a tested release pipeline.
# Run on Debian 13 (trixie) amd64, as root, in a VM first.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SUITE="trixie"
ARCH="amd64"
WORKDIR="${WORKDIR:-$SCRIPT_DIR/build/live}"
PACKAGES_FILE="$SCRIPT_DIR/config/packages.txt"

log() { printf '[velaos] %s\n' "$*"; }
die() { echo "[velaos] ERROR: $*" >&2; exit 1; }

[ "$(id -u)" -eq 0 ] || die "live-build needs root. Re-run: sudo $0"
command -v lb >/dev/null 2>&1 || die "live-build not found. Install: sudo apt install live-build debootstrap"
command -v debootstrap >/dev/null 2>&1 || die "debootstrap not found. Install: sudo apt install debootstrap"
[ -f "$PACKAGES_FILE" ] || die "packages file missing: $PACKAGES_FILE"
if [ -r /etc/os-release ]; then
  # shellcheck disable=SC1091
  . /etc/os-release
  if [ "${ID:-}" != "debian" ]; then
    log "WARNING: host is ${ID:-unknown}, not Debian. Build may fail; use a Debian 13 VM."
  elif [ "${VERSION_CODENAME:-}" != "trixie" ]; then
    log "WARNING: host Debian codename is ${VERSION_CODENAME:-unknown}, VelaOS targets trixie (13)."
  fi
fi

log "Preparing live-build tree in $WORKDIR"
mkdir -p "$WORKDIR"
cd "$WORKDIR"

lb config \
  --distribution "$SUITE" \
  --architectures "$ARCH" \
  --archive-areas "main contrib non-free non-free-firmware" \
  --binary-images iso-hybrid \
  --bootappend-live "boot=live components quiet splash username=vela hostname=velaos" \
  --iso-application "VelaOS" \
  --iso-volume "VELAOS"

mkdir -p config/package-lists
grep -vE '^\s*(#|$)' "$PACKAGES_FILE" > config/package-lists/velaos.list.chroot
log "Packages: $(wc -l < config/package-lists/velaos.list.chroot)"

# Session configs into the skeleton home (new users + live user inherit these)
mkdir -p config/includes.chroot/etc/skel/.config
for d in labwc waybar fuzzel mako foot gtk-3.0; do
  cp -r "$SCRIPT_DIR/config/$d" config/includes.chroot/etc/skel/.config/
done
cp "$SCRIPT_DIR/config/mimeapps.list" config/includes.chroot/etc/skel/.config/
chmod +x config/includes.chroot/etc/skel/.config/labwc/autostart
mkdir -p config/includes.chroot/usr/share/backgrounds/velaos
cp "$SCRIPT_DIR"/assets/wallpapers/*.png config/includes.chroot/usr/share/backgrounds/velaos/
mkdir -p config/includes.chroot/etc/greetd
cp "$SCRIPT_DIR/config/greetd/config.toml" config/includes.chroot/etc/greetd/config.toml

# Chroot hooks: services, Flathub, zram, branding
mkdir -p config/hooks/live
cat > config/hooks/live/0100-velaos.hook.chroot <<'HOOK'
#!/bin/sh
set -e
systemctl enable greetd NetworkManager bluetooth 2>/dev/null || true
flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo || true
printf 'ALGO=zstd\nPERCENT=50\n' > /etc/default/zramswap || true
sed -i 's/^PRETTY_NAME=.*/PRETTY_NAME="VelaOS (Debian 13)"/' /etc/os-release || true
HOOK
chmod +x config/hooks/live/0100-velaos.hook.chroot

log "Building ISO (downloads packages, can take 20-60 minutes)..."
lb build

log "Done. ISO(s):"
ls -lh ./*.iso 2>/dev/null || die "No ISO produced - check binary.log in $WORKDIR"
log "Test in a VM before writing to USB. Verify checksums before sharing."
