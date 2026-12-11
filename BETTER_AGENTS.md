In this file, the agents must maintain the change history, record the decisions made, keep an up-to-date map of all repository files explaining their purpose, explain the directives to be followed, and document how new decisions translate into new or updated directives and files. This documentation file can grow as much as convenience requires.

# OpenBSD 8 desktops for VirtualBox

This repository builds four OpenBSD 8.0/amd64 virtual hard disks. Each starts at a graphical login with one desktop installed. The [README](README.md) is the public setup guide and download index.

## Maintaining the repository instructions

- For every repository change, update this file in the same change. Record the date, the decision, its reason when known, and the affected files in the change history. If the decision changes how future work should be done, revise the corresponding directive here.
- When a file is added, renamed, repurposed, or removed, update its entry in the file map below. Compare the map with `git ls-files`, including dotfiles and workflow files. Release downloads and temporary build products live outside that map.
- Keep the opening paragraph of this file verbatim. Keep the entire contents of `AGENTS.md` as the single sentence “Read, follow, and update BETTER_AGENTS.md. This applies to any modification to the repository.”

## Project decisions and the files they govern

| When changing… | Decision to preserve and where it applies |
| --- | --- |
| The installer or package selection | Authenticate `install80.iso` against the signed manifest with the pinned OpenBSD 8.0 base key before booting it. Install the distribution sets from that ISO. Keep each edition’s package selection in `guest/packages.sh`. Its patch step waits for the first kernel relink before running `syspatch`. See `build_guest.py` and `editions/checkpoint.py`. |
| Guest provisioning | Keep everyday graphical login under `desktop` and local administration via `su`. The initial passwords are public and the guides explain how to change both. Configure `em0` for DHCP, disable direct root SSH login, remove saved leases and SSH host keys, and return the console to `pc0`. Before powering off, check the relinker’s completion message and verify `/bsd` against `/var/db/kernel.SHA256`. See `guest/provision.sh` and the Xfce refresh path in `update_existing_disk.py`. |
| The original Xfce disk | The public Xfce ZIP came from refreshing an existing installation. Use `build.yml` and `make_disk.sh` for a fresh build, `refresh.yml` to update a released disk, and `legacy-proof.yml` to check the published download in VirtualBox. The Xfce offline guide and release notes belong to this ZIP. |
| GNOME, Plasma, or cwm images | Prepare a separate powered-off package checkpoint per edition. `editions/get-checkpoint.sh` accepts a preparation run ID or looks for the newest available matching checkpoint on `main`. Verify its checksum and QCOW2 structure, provision an overlay, and compare the exported standalone VDI sector for sector with its source. See `prepare.yml`, `release.yml`, and `build_guest.py`. |
| Desktop sessions | Xfce uses xenodm. GNOME uses GDM with a username prompt and opens the installed workspace with Tour available on demand. Plasma uses xenodm and an X11 session. cwm uses xenodm and the shortcut-driven session in `guest/cwm/`. Change the session setup, affected shortcut guides, and corresponding checks together. |
| Claims about testing | Match each claim to its edition, hypervisor, memory, and recorded result. The full check covers graphical login, a working xterm, address and route, outbound HTTPS, and a second boot back to the greeter. For Plasma, wait for its panel. For cwm, exercise the file manager and lock/unlock shortcuts. Run VirtualBox checks on a disposable VDI copy and QEMU checks on an overlay so the release VDI retains its digest. See `editions/check.py`, `editions/vbox.py`, `editions/emulator.py`, and `verify_desktop.py`. |
| A download or its documentation | Xfce ships as a ZIP with its own checksum and an internal VDI checksum. For GNOME, Plasma, and cwm, test the numbered 7-Zip archive, compare the extracted VDI hash with the original, and check every uploaded asset’s size and SHA-256 before taking the release out of draft. Use the edition’s inventory, report, screenshots, and actual archive parts when updating its README entry. See `editions/package.sh` and `editions/publish.sh`. |
| Attribution and licensing | Preserve “Created and directed by Alfredo Llaquet-Alsina. Implemented by ChatGPT.” The project applies the Unlicense to its original work. Both packaging paths include `LICENSE` and `THIRD-PARTY-NOTICES.txt` to identify the scope and preserve the notices for bundled software. |

### VirtualBox settings and recorded results

The README recommends two virtual CPUs, legacy BIOS, I/O APIC, SATA/AHCI port 0, USB Tablet, NAT with the 82540EM adapter, and disabled 3D acceleration. It recommends **VMSVGA** and suggests trying **VBoxVGA** if the display stays black or the desktop fails to appear after login. The VirtualBox verifier currently selects **VBoxVGA** with 128 MB of video memory. The offline Xfce guide and the generated edition guides also specify VBoxVGA. Report the controller used by the test when citing a result.

| Edition | README RAM | README video memory | Virtual disk capacity | Recorded result relevant to setup |
| --- | ---: | ---: | ---: | --- |
| Xfce | 3 GiB | 64 MB | 16 GiB | The README records VirtualBox 7.2.22 checks on FreeBSD 15 and Ubuntu 24.04 hosts. |
| GNOME | 6 GiB | 128 MB | 48 GiB | The full check passed at 6 GiB. At 4 GiB the greeter appeared, but the desktop account’s GNOME Shell missed the five-minute deadline. |
| KDE Plasma | 6 GiB | 128 MB | 48 GiB | The full check passed at 6 GiB. One 4 GiB trial reached the desktop. Another showed wallpaper without its panel. |
| cwm | 3 GiB | 128 MB | 48 GiB | The full check exercised graphical login, the file manager, xterm input, locking and unlocking, networking, and reboot. |

In `.github/workflows/release.yml`, the 6 GiB full check is required for GNOME and Plasma. The 4 GiB trial has a separate report and can fail without blocking publication. The workflow defaults to VirtualBox 7.2.22 and can also run under QEMU. The verification report names the backend used.

## Change history

Earlier entries cite commits on `main`. The file map describes the tree after the November 30 documentation change.

| Date | Change and resulting maintenance decision |
| --- | --- |
| 2026-11-26 | The project began with the Xfce README and build workflow. It added unattended installation, graphical verification, and ZIP packaging, then kept a reusable package checkpoint, added serial diagnostics, and verified the relinked kernel before VDI export. See `7a6a948`, `2bc088d`, `4ddb319`, `60e924a`, and `7f95d93`. |
| 2026-11-27 | The public Xfce refresh gained an offline guide, public first-login credentials, and an installed-image inventory. The project adopted the Unlicense and added third-party notices. The README clarified RAM, disk capacity, AHCI attachment, and the empty IDE optical drive. See `80497be`, `cc4b78b`, `eff977c`, and `b55420f`. |
| 2026-11-27 | GNOME, Plasma, and cwm gained separate checkpoints, session setup, graphical checks, and release packaging. The original Xfce ZIP gained its own VirtualBox verification path and screenshot. See `b5097d3`, `6756d2e`, `872aa8f`, `f20dd4f`, and `79fed51`. |
| 2026-11-27 | Verification moved to independent VirtualBox disk copies to preserve the release checksum. GNOME checks learned to wait for GDM to paint its password prompt, then verify terminal input outside Activities. The GNOME setup records the Tour default before first login. cwm setup and tests accounted for the unlock wake key and exercised the file-manager window. See `dc39903`, `022cd15`, `29dcfb9`, `6a19c71`, `040e341`, `80176ec`, `8690e7c`, `98b4f86`, and `26c9b90`. |
| 2026-11-27 | Checkpoint selection became edition-specific when looking up the newest preparation. GNOME and Plasma kept the required 6 GiB test and gained a separately reported 4 GiB outcome. The README linked the verified downloads and explained their preparation, sizes, and test evidence. See `19fdb03`, `1274242`, `edf318a`, `77b8eaf`, and `b6d80fc`. |
| 2026-11-28 | The README clarified the VirtualBox wizard, showed the desktop screenshots, and added a GNOME screen-blanking note. See `cc27a52`. |
| 2026-11-29 | The README changed its graphics recommendation to VMSVGA, retained VBoxVGA in display troubleshooting, and explained how to resume a boot paused by VirtualBox. The change affected the README alone. See `fc75701`. |
| 2026-11-30 | Created `development` at `main` commit `fc75701`. That tree contained neither repository instruction file. Added the one-sentence `AGENTS.md` and established `BETTER_AGENTS.md` as the place to maintain directives, decisions, change history, and the file map. |
| 2026-12-04 | Updated the required opening paragraph in `BETTER_AGENTS.md`. In `README.md`, placed About the Author immediately before the Nerd Section, moved the attribution directly below the title, and made License a subsection of the Nerd Section. Prepared the documentation-only promotion from `development` to `main` with no release or GitHub Actions run. |
| 2026-12-04 | Corrected the guest name from FreeBSD to OpenBSD in the GNOME screen-blanking instructions in `README.md`. |
| 2026-12-05 | Added a workaround to `README.md` for GNOME users whose GTK apps show black windows. The troubleshooting table explains how to open xterm and set the Cairo renderer through a per-user autostart entry. |
| 2026-12-05 | Introduced the GNOME instructions in the “What to check” column of `README.md` with “Try the following workaround.” |

## File map

Each link names one tracked file relative to the repository root.

### Repository guides, notices, and screenshot

| File | Purpose |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Directs every repository change to this maintenance guide. |
| [`BETTER_AGENTS.md`](BETTER_AGENTS.md) | Records the repository directives, their history and rationale, and the purpose of each tracked file. |
| [`README.md`](README.md) | Public download index for all four editions, with VirtualBox settings, screenshots, troubleshooting, and explanations of the build and its verification. |
| [`OpenBSD8-VM-for-VirtualBox-INSTRUCTIONS.txt`](OpenBSD8-VM-for-VirtualBox-INSTRUCTIONS.txt) | Standalone Xfce guide shipped in the ZIP. Covers setup, first login, shutdown, troubleshooting, and the installed system. |
| [`RELEASE-NOTES.md`](RELEASE-NOTES.md) | Text used for the fresh and refreshed Xfce GitHub releases, including initial login, download verification, and compatibility information. |
| [`LICENSE`](LICENSE) | Unlicense text for the project’s original work. |
| [`THIRD-PARTY-NOTICES.txt`](THIRD-PARTY-NOTICES.txt) | Explains the separate licenses of the software in the disk and identifies the project as independent. |
| [`.gitignore`](.gitignore) | Excludes Python bytecode, the build directory, QCOW2 and VDI images, and ZIP archives from ordinary Git adds. |
| [`images/xfce.png`](images/xfce.png) | README screenshot of the published Xfce desktop running in VirtualBox 7.2.22. |

### GitHub Actions workflows

| File | Purpose |
| --- | --- |
| [`.github/workflows/build.yml`](.github/workflows/build.yml) | Manually builds and tests a fresh Xfce disk, optionally restores a checkpoint, and publishes the ZIP or retains it as an artifact if publication fails. |
| [`.github/workflows/refresh.yml`](.github/workflows/refresh.yml) | Manually refreshes a released Xfce VDI, verifies the source and updated disk, and publishes a ZIP with the inventory and instructions. |
| [`.github/workflows/legacy-proof.yml`](.github/workflows/legacy-proof.yml) | Checks the published Xfce ZIP and VDI hashes and verifies graphical use in VirtualBox. Runs on manual dispatch or a push that changes this workflow file. |
| [`.github/workflows/prepare.yml`](.github/workflows/prepare.yml) | Installs GNOME, Plasma, and cwm packages in separate jobs and retains verified checkpoints for two days. Runs on manual dispatch or a push that changes this workflow file. |
| [`.github/workflows/release.yml`](.github/workflows/release.yml) | Manually verifies and publishes one or all of GNOME, Plasma, and cwm from their checkpoints. Controls backend selection, the required full check, and the 4 GiB trials. |

### Image construction and original Xfce verification

| File | Purpose |
| --- | --- |
| [`build_guest.py`](build_guest.py) | Authenticates the installer ISO, serves installer answers and guest scripts, drives QEMU, and exports a standalone disk after comparing guest-visible sectors when converting. |
| [`make_disk.sh`](make_disk.sh) | Orchestrates the fresh Xfce build, validates checkpoint credentials, verifies the exported VDI, and assembles and checks the ZIP. |
| [`update_existing_disk.py`](update_existing_disk.py) | Boots an overlay on an existing Xfce VDI, changes and verifies both account passwords, collects the system inventory, cleans guest identity, and exports a separate VDI. |
| [`verify_desktop.py`](verify_desktop.py) | Checks both Xfce accounts, xenodm, the desktop and interactive terminal, networking, and a distinct second boot. Its command-line entry point uses a disposable QEMU overlay. |

### Edition preparation, verification, and publication

| File | Purpose |
| --- | --- |
| [`editions/host.sh`](editions/host.sh) | Prepares the disposable Ubuntu runner with QEMU, disk tools, OCR, and Python dependencies. Makes KVM accessible when available. |
| [`editions/checkpoint.py`](editions/checkpoint.py) | Calls the installer and package stage for one of GNOME, Plasma, or cwm and leaves a powered-off 48 GiB virtual disk checkpoint. |
| [`editions/get-checkpoint.sh`](editions/get-checkpoint.sh) | Finds or waits for the requested edition’s preparation artifact, downloads it, verifies its SHA-256 manifest, and checks its QCOW2 structure. |
| [`editions/vbox-host.sh`](editions/vbox-host.sh) | Installs the pinned VirtualBox 7.2.22 package on the Ubuntu runner, verifies its digest and version, and prepares the kernel driver. |
| [`editions/vbox.py`](editions/vbox.py) | Starts a headless VirtualBox VM with a disposable VDI copy, provides keyboard input and screenshots, and retains the VM log. |
| [`editions/emulator.py`](editions/emulator.py) | Provides the QEMU backend for edition checks, with a disposable overlay by default, monitor access, console logging, and loopback SSH forwarding. |
| [`editions/remote.py`](editions/remote.py) | Supplies guest SSH and su access, QEMU monitor input and screenshots, bounded waits, and diagnostic redaction for image checks. |
| [`editions/check.py`](editions/check.py) | Exercises the selected desktop, records the package inventory, screenshots and verification report, and supports the shorter low-memory trial. |
| [`editions/focus.c`](editions/focus.c) | X11 helper compiled in the disposable guest when the GNOME or Plasma test needs to give keyboard focus back to its xterm. |
| [`editions/legacy-proof.py`](editions/legacy-proof.py) | Runs the original Xfce verification routine against a disposable copy of the released VDI under VirtualBox at 3072 MiB. |
| [`editions/instructions.py`](editions/instructions.py) | Generates the printable START-HERE.txt for a numbered archive from the system, edition, RAM setting, and disk name. |
| [`editions/package.sh`](editions/package.sh) | Collects guides and evidence, creates and tests numbered 7-Zip volumes, verifies the VDI streamed from the archive, and writes download checksums. |
| [`editions/publish.sh`](editions/publish.sh) | Creates the edition’s draft release, compares uploaded asset sizes and SHA-256 digests with local files, then publishes the draft. |

### OpenBSD guest provisioning

| File | Purpose |
| --- | --- |
| [`guest/packages.sh`](guest/packages.sh) | Waits for kernel relinking, applies signed base patches, selects packages for the requested edition, and retries package installation on failure. |
| [`guest/provision.sh`](guest/provision.sh) | Configures Xfce or calls the edition-specific setup, configures SSH, the console and DHCP, clears clone identity, and checks the kernel before shutdown. |
| [`guest/edition-desktop.sh`](guest/edition-desktop.sh) | Configures GNOME, Plasma, or cwm services and session startup, assigns ownership of the desktop home, and records installed packages. |
| [`guest/gdm.sh`](guest/gdm.sh) | Configures GDM’s username prompt and sets and verifies the GNOME Shell Tour preference for the installed version. |
| [`guest/greeter.sh`](guest/greeter.sh) | Styles the cwm xenodm prompt and replaces its setup script with a plain greeter background. |

### cwm session, tools, and desktop account defaults

| File | Purpose |
| --- | --- |
| [`guest/cwm/install.sh`](guest/cwm/install.sh) | Installs the home-directory defaults, helper commands and keyboard guide, generates the wallpaper, and writes the account’s .xsession. |
| [`guest/cwm/KEYS.txt`](guest/cwm/KEYS.txt) | In-guest keyboard reference, including workspaces, launching programs, screen locking, and logout. |
| [`guest/cwm/bin/mvm-cwm-session`](guest/cwm/bin/mvm-cwm-session) | Starts the D-Bus session if needed, loads X resources and wallpaper, launches the desktop utilities, and starts cwm. |
| [`guest/cwm/bin/mvm-keys`](guest/cwm/bin/mvm-keys) | Opens the installed keyboard guide in xterm and waits for Enter before closing it. |
| [`guest/cwm/bin/mvm-launch`](guest/cwm/bin/mvm-launch) | Opens the styled, case-insensitive dmenu program launcher. |
| [`guest/cwm/bin/mvm-screenshot`](guest/cwm/bin/mvm-screenshot) | Saves a timestamped PNG under Pictures/Screenshots and sends a desktop notification. |
| [`guest/cwm/home/.cwmrc`](guest/cwm/home/.cwmrc) | Defines cwm borders, gaps, key bindings, workspace controls, and the rules for tint2 and Conky windows. |
| [`guest/cwm/home/.Xresources`](guest/cwm/home/.Xresources) | Sets xterm’s font, colors, scrollback, border, and clipboard behavior. |
| [`guest/cwm/home/.gtkrc-2.0`](guest/cwm/home/.gtkrc-2.0) | Selects the GTK 2 theme, icons, and font. |
| [`guest/cwm/home/.config/conky/conky.conf`](guest/cwm/home/.config/conky/conky.conf) | Places the system monitor on the desktop and displays CPU, memory, disk usage, uptime, and two shortcuts. |
| [`guest/cwm/home/.config/dunst/dunstrc`](guest/cwm/home/.config/dunst/dunstrc) | Sets notification placement, appearance, urgency colors, and timeouts. |
| [`guest/cwm/home/.config/gtk-3.0/settings.ini`](guest/cwm/home/.config/gtk-3.0/settings.ini) | Sets the GTK 3 dark Adwaita theme, dark preference, icons, and font. |
| [`guest/cwm/home/.config/gtk-4.0/settings.ini`](guest/cwm/home/.config/gtk-4.0/settings.ini) | Sets the GTK 4 dark preference, icon theme, and font. |
| [`guest/cwm/home/.config/picom/picom.conf`](guest/cwm/home/.config/picom/picom.conf) | Selects XRender compositing and disables shadows, fading, and vertical synchronization. |
| [`guest/cwm/home/.config/qt6ct/qt6ct.conf`](guest/cwm/home/.config/qt6ct/qt6ct.conf) | Selects the Qt 6 application style, icon theme, and dialog setting. |
| [`guest/cwm/home/.config/tint2/tint2rc`](guest/cwm/home/.config/tint2/tint2rc) | Defines the bottom panel, task buttons, system tray, and clock. |
| [`guest/cwm/home/.config/zathura/zathurarc`](guest/cwm/home/.config/zathura/zathurarc) | Sets the document viewer’s general, status bar, and input bar colors and its font. |

## December 11, 2026 — Test the existing disks before packaging them

Use the original release files and verify their SHA-256 checksums. Test only a disposable copy with the settings readers will enter in VirtualBox. Keep the results and the unchanged disk's SHA-256 checksum together so a different disk cannot inherit the report.

- `.github/workflows/repackage.yml` runs the requested checks on development.
- `collection/editions.json` lists the original download, checksums and hardware settings for each desktop.
- `collection/refresh.py` authenticates the download and compares the disk before and after the test.
- `collection/verify.sh` selects the appropriate VirtualBox checks, runs them and checks the results.

After proving a second boot, require OpenBSD to shut itself down. The test in `editions/vbox.py` waits for VirtualBox to report Powered Off before cleanup. The edition checks in `editions/check.py` and `editions/legacy-proof.py` use the guest administrator account to request shutdown.

OpenBSD shut down its Xfce test copy while VirtualBox still held the console lock. Retry only the temporary invalid-object-state response from VirtualBox until the machine state is readable. Other errors still fail the test.

Added `collection/guide.py` for the offline instructions, `collection/package.sh` for six-file ZIP archives, `collection/publish.sh` to check the uploaded files, and `collection/audit.py` to test the unsigned public download against the original disk. The workflow in `.github/workflows/release-zips.yml` requires a successful VirtualBox test of each edition before publication.
