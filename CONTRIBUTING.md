# Contributing to VelaOS

Thanks for looking. VelaOS is small and friendly; here is how to help.

## Good first contributions

- Test the session configs on real old hardware and report RAM/boot numbers.
- Improve docs: install tips for specific laptops are gold.
- Wallpapers: original work only, 1920x1080+, no logos you do not own.
- Package list review: smaller is better; justify every addition.

## Ground rules

- Keep it light. If a change adds idle RAM, say how much and why it is worth it.
- No telemetry, no ads, no dark patterns. Ever.
- Be honest in docs and commits about what is tested vs. planned.
- Match the existing style; shell scripts use `set -euo pipefail` and pass
  `bash -n` (run `make check`).

## Workflow

Fork, branch, make the change, test what you can, open a pull request with a
short description of what you tested and on what hardware/VM.
