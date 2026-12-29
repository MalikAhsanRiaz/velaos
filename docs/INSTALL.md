# Installing VelaOS

> Honest status: there is no official VelaOS ISO download yet. This page
> describes how installation will work and how to build/try it today.

## Requirements

- 64-bit PC or laptop (roughly 2012 or newer), 2 GB RAM minimum, 4 GB
  recommended, 16 GB storage minimum.
- A USB stick (4 GB+) for the live image.
- Back up your files first. Installing any OS can erase a disk if you pick
  the wrong option.

## Try it live (once an ISO exists)

1. Download the ISO and its SHA256 checksum; verify the checksum.
2. Write it to USB with balenaEtcher, Ventoy, or `dd`.
3. Boot from USB (usually F12 / F8 / Esc at power-on for the boot menu).
4. Pick "Try VelaOS" — nothing is written to your disk in live mode.
5. Check Wi-Fi, sound, suspend, and brightness. If those work live, they
   will work installed.

## Install

1. From the live session, open "Install VelaOS".
2. Choose language, keyboard, timezone, and Wi-Fi.
3. Disk options: erase whole disk (simplest for reviving an old laptop),
   install alongside, or manual partitioning.
4. Create your user, set a password, optionally enable disk encryption.
5. Reboot, remove the USB, and run the first-time setup (wallpaper, dock
   position, browser choice, Flatpak apps).

## Old laptop tips

- **An SSD is the single best upgrade.** Even a cheap 120 GB SATA SSD makes
  a 2014 laptop feel twice as fast.
- **RAM:** 4 GB is the sweet spot; 8 GB if the slot is free and cheap.
- **Wi-Fi firmware:** some Intel/Broadcom cards need non-free firmware,
  included in the image; if Wi-Fi is missing live, plug in Ethernet once
  and run updates.
- **Battery:** TLP/power-profiles-daemon defaults favour battery on AC-off;
  check battery health before blaming the OS for short runtime.
- **Heat:** clean the fan and vents. Old thermal paste is a real thing.
- **Secure Boot:** the image aims to boot with Secure Boot on; if your
  firmware is picky, disabling it is a documented fallback, not a secret.

## Build it yourself today

On Debian 13:

```bash
sudo apt install live-build git
git clone <this-repo> velaos && cd velaos
./build/build-iso.sh
```

The script assembles a live-build tree from `config/packages.txt` and the
session configs. It is a starting point: expect to iterate, test in a VM
first, and read the live-build manual for anything beyond the basics.
