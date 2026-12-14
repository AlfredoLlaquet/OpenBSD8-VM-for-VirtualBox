In this file, the agents must maintain the change history, record the decisions made, keep an up-to-date map of all repository files explaining their purpose, explain the directives to be followed, and document how new decisions translate into new or updated directives and files. This documentation file can grow as much as convenience requires. At the same time, information about old decisions, functionalities, or actions that are no longer applicable and whose interest has become only historic may be erased.

# OpenBSD 8 desktops for VirtualBox

This repository builds four OpenBSD 8.0/amd64 virtual hard disks. Each starts at a graphical login with one desktop installed. The [README](README.md) is the public setup guide and download index.

## Working rules for every change

- Alfredo Llaquet-Alsina directs the project. ChatGPT implements the changes he authorizes. Treat upstream repositories as read-only. Never send a change, issue, pull request or message to an upstream project. Check the owner, repository, branch and current commit before writing.
- Favor reliability, performance and predictable recovery. Choose the simplest design that meets the current requirements, even when it replaces an earlier approach. Follow a change through every affected script, workflow, test and guide. Check both the new behavior and the features that already work.
- Write in plain American English, including messages, comments and commit descriptions. Give readers enough information to recognize success and recover from errors. Keep the public guide, linked table of contents, author credit, technical explanation and file map current. Review the finished writing separately after testing.
- Ask for essential choices before starting a long operation. Show progress, explain warnings when they occur and summarize them afterward. Allow people to pause, resume or cancel where possible. Reuse verified results. Continue independent work when one item fails. Protect original data and never publish an unverified replacement.
- Keep the code easy to find, test and change. Give each component one clear purpose. Avoid unnecessary layers and duplicate instructions. Use one agent unless Alfredo authorizes more. A coordinator checks everyone’s work and preserves it before starting unattended jobs.
- Keep work on the designated working branch until Alfredo approves publication. Verify all releases before updating the public links there. Advance `main` only by fast-forward, then read both branch positions back from GitHub. Do not start a build for a change to the documentation alone.

## Before launching GitHub Actions

The coordinator must first collect every participant’s current changes, commit and push them to GitHub, and confirm the remote branch contains them. Keep one current recovery section in this file. Before launch, record what is complete, what remains, any unresolved problem, the tests to run and the next step. Add the run number as soon as GitHub assigns it. A successor must be able to resume from the repository. Use documentation-only commits for status updates and rerun only the affected jobs.

## Maintaining the repository instructions

- For every repository change, update this file in the same change. Record the date, the decision, its reason when known, and the affected files in the change history. If the decision changes how future work should be done, revise the corresponding directive here.
- When a file is added, renamed, repurposed, or removed, update its entry in the file map below. Compare the map with `git ls-files`, including dotfiles and workflow files. Release downloads and temporary build products live outside that map.
- Keep the opening paragraph of this file verbatim. Keep the entire contents of `AGENTS.md` as the single sentence “Read, follow, and update BETTER_AGENTS.md. This applies to any modification to the repository.”

- Work on the working branch. Keep upstream projects read-only. When Alfredo requests promotion, check the releases from the working branch, update the download links there and then fast-forward `main`. Keep every download used by `main` available throughout review.
- Use plain American English in every guide and script. Keep the same headings, download table, screen-by-screen instructions, attribution, author paragraph and final Nerd Section across the three BSD desktop repositories. Report the exact memory values VirtualBox requests in MB and put the processor count next to each one. Explain every genuine difference between editions.
- Ordinary documentation changes must not install a system, build a disk, or publish a download. Use the manual build or password reset workflows only when an actual change to a guest is requested.

## Project decisions and the files they govern

| When changing… | Decision to preserve and where it applies |
| --- | --- |
| The installer or package selection | Authenticate `install80.iso` against the signed manifest with the pinned OpenBSD 8.0 base key before booting it. Install the distribution sets from that ISO. Keep each edition’s package selection in `guest/packages.sh`. Its patch step waits for the first kernel relink before running `syspatch`. See `build_guest.py` and `editions/checkpoint.py`. |
| Guest provisioning | Keep everyday graphical login under `desktop` and local administration via `su`. The initial passwords are public and the guides explain how to change both. Configure `em0` for DHCP, disable direct root SSH login, remove saved leases and SSH host keys, and return the console to `pc0`. Before powering off, check the relinker’s completion message and verify `/bsd` against `/var/db/kernel.SHA256`. See `guest/provision.sh` and the Xfce refresh path in `update_existing_disk.py`. |
| The original Xfce disk | The original public ZIP supplied the installed disk for the first Xfce archive with the common guide. Keep the disk unchanged when editing the guide. Only `build.yml` and `make_disk.sh` install Xfce from scratch. Use `refresh.yml` to reset passwords on a separate disk and `legacy-proof.yml` to test an existing ZIP release in VirtualBox. Both take a release tag and call `editions/get-xfce.sh`. |
| GNOME, Plasma, or cwm images | Prepare a separate powered-off package checkpoint per edition. `editions/get-checkpoint.sh` accepts a preparation run ID or looks for the newest available matching checkpoint on `main`. Verify its checksum and QCOW2 structure, provision an overlay, and compare the exported standalone VDI sector for sector with its source. See `prepare.yml`, `release.yml`, and `build_guest.py`. |
| Desktop sessions | Xfce uses xenodm. GNOME uses GDM with a username prompt and opens the installed workspace with Tour available on demand. Plasma uses xenodm and an X11 session. cwm uses xenodm and the shortcut-driven session in `guest/cwm/`. Change the session setup, affected shortcut guides, and corresponding checks together. |
| Claims about testing | Match each claim to its edition, hypervisor, memory, and recorded result. The full check covers graphical login, a working xterm, address and route, outbound HTTPS, a second boot back to the login screen, and a guest-requested shutdown confirmed by VirtualBox. For Plasma, wait for its panel. For cwm, exercise the file manager and lock/unlock shortcuts. Run VirtualBox checks on a disposable VDI copy and QEMU checks on an overlay so the release VDI retains its digest. See `editions/check.py`, `editions/vbox.py`, `editions/emulator.py`, and `verify_desktop.py`. |
| A download or its documentation | All four releases use ZIP archives, with numbered parts only when needed. Include exactly the VDI, `START-HERE.txt`, `SHA256SUMS`, `IMAGE-INFO.txt`, `LICENSE` and `THIRD-PARTY-NOTICES.txt`. Publish the compressed parts, download checksums, guides, inventory, test report and screenshots. Never offer the VDI separately. When changing documentation, use `collection/refresh.py` to preserve the installed disk. Verify the SHA-256 of each original, test only a copy, compare the disk streamed out of the archive and check every upload before publication. Download the public files again and verify the delivered disk with `collection/audit.py` before updating README links and sizes. |
| Attribution and licensing | Preserve “Created and directed by Alfredo Llaquet-Alsina. Implemented by ChatGPT.” The project applies the Unlicense to its original work. All editions include `LICENSE` and `THIRD-PARTY-NOTICES.txt` to identify the scope and preserve the notices for bundled software. |

### VirtualBox settings and recorded results

Use two processors, legacy BIOS, I/O APIC, SATA port 0 on an AHCI controller, USB Tablet, NAT with the Intel 82540EM adapter, VMSVGA and disabled 3D acceleration. Earlier automated tests used VBoxVGA and 128 MB of video memory for all four editions. In [run 48837030144](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48837030144), all four passed their graphical login, terminal, networking and reboot tests on VMSVGA. The current VirtualBox tests match the settings in the README and the offline guides. Check `collection/editions.json`, `collection/verify.sh`, `editions/vbox.py` and `editions/legacy-proof.py` together whenever hardware settings change.

| Edition | RAM (MB) | Video memory (MB) | Virtual disk capacity | Previous observations |
| --- | ---: | ---: | ---: | --- |
| Xfce | 3072 | 64 | 16 GiB | The original installation ran on FreeBSD 15 and Ubuntu 24.04 hosts with VirtualBox 7.2.22. |
| GNOME | 6144 | 128 | 48 GiB | At 4096 MB the login window appeared, but GNOME Shell missed the five-minute deadline after login. |
| KDE Plasma | 6144 | 128 | 48 GiB | At 4096 MB one trial reached the desktop. Another showed wallpaper without the panel. |
| cwm | 3072 | 128 | 48 GiB | Checks include opening and closing the file manager and locking and unlocking the screen. |

For a new GNOME or Plasma build, `.github/workflows/release.yml` requires the full test at 6144 MB. A separate 4096 MB trial can fail without blocking publication. Keep the result with its original test conditions.

## Change history

The early entries cite commits on `main`. The file map describes the current branch.

| Date | Change and resulting maintenance decision |
| --- | --- |
| 2026-11-26 | The project began with the Xfce README and build workflow. It added unattended installation, graphical verification, and ZIP packaging, then kept a reusable package checkpoint, added serial diagnostics, and verified the relinked kernel before VDI export. See `7a6a948`, `2bc088d`, `4ddb319`, `60e924a`, and `7f95d93`. |
| 2026-11-27 | The public Xfce refresh gained an offline guide, public first-login credentials, and an installed-image inventory. The project adopted the Unlicense and added third-party notices. The README clarified RAM, disk capacity, AHCI attachment, and the empty IDE optical drive. See `80497be`, `cc4b78b`, `eff977c`, and `b55420f`. |
| 2026-11-27 | GNOME, Plasma, and cwm gained separate checkpoints, session setup, graphical checks, and release packaging. The original Xfce ZIP gained its own VirtualBox verification path and screenshot. See `b5097d3`, `6756d2e`, `872aa8f`, `f20dd4f`, and `79fed51`. |
| 2026-11-27 | Verification moved to independent VirtualBox disk copies to preserve the release checksum. GNOME checks learned to wait for GDM to paint its password prompt, then verify terminal input outside Activities. The GNOME setup records the Tour default before first login. cwm setup and tests accounted for the unlock wake key and exercised the file-manager window. See `dc39903`, `022cd15`, `29dcfb9`, `6a19c71`, `040e341`, `80176ec`, `8690e7c`, `98b4f86`, and `26c9b90`. |
| 2026-11-27 | Checkpoint selection became edition-specific when looking up the newest preparation. GNOME and Plasma kept the required 6144 MB test and gained a separately reported 4096 MB outcome. The README linked the verified downloads and explained their preparation, sizes, and test evidence. See `19fdb03`, `1274242`, `edf318a`, `77b8eaf`, and `b6d80fc`. |
| 2026-11-28 | The README clarified the VirtualBox wizard, showed the desktop screenshots, and added a GNOME screen-blanking note. See `cc27a52`. |
| 2026-11-29 | The README changed its graphics recommendation to VMSVGA, retained VBoxVGA in display troubleshooting, and explained how to resume a boot paused by VirtualBox. The change affected the README alone. See `fc75701`. |
| 2026-11-30 | Created the working branch at `main` commit `fc75701`. That tree contained neither repository instruction file. Added the one-sentence `AGENTS.md` and established `BETTER_AGENTS.md` as the place to maintain directives, decisions, change history, and the file map. |
| 2026-12-04 | Updated the required opening paragraph in `BETTER_AGENTS.md`. In `README.md`, placed About the Author immediately before the Nerd Section, moved the attribution directly below the title, and made License a subsection of the Nerd Section. Prepared the documentation-only promotion from the working branch to `main` with no release or GitHub Actions run. |
| 2026-12-04 | Corrected the guest name from FreeBSD to OpenBSD in the GNOME screen-blanking instructions in `README.md`. |
| 2026-12-05 | Added a workaround to `README.md` for GNOME users whose GTK apps show black windows. The troubleshooting table explains how to open xterm and set the Cairo renderer through a per-user autostart entry. |
| 2026-12-05 | Introduced the GNOME instructions in the “What to check” column of `README.md` with “Try the following workaround.” |
| 2026-12-11 | Adopted the same download table, VirtualBox instructions, first-login guidance and packaging as the FreeBSD and Other BSD collections. `README.md` and the guides generated by `collection/guide.py` show memory in MB beside the number of processors. Separate steps show how to finish creating, configure and start the machine. The new guide and release scripts replace `OpenBSD8-VM-for-VirtualBox-INSTRUCTIONS.txt`, `RELEASE-NOTES.md`, `editions/instructions.py`, `editions/package.sh` and `editions/publish.sh`. |
| 2026-12-11 | Kept the original disks as the source for new ZIP archives. Alfredo chose ZIP for all editions. Download every part when the file is split and start extraction from the file ending in `.zip`. `collection/`, `repackage.yml` and `release-zips.yml` separate changes to packaging from fresh installations and password resets. Updated the manual workflows to use the common format, removed the automatic build on edits to `prepare.yml`, and taught `editions/get-xfce.sh` to check both single and split Xfce ZIP downloads. Every publication workflow now requires the VirtualBox desktop test. QEMU remains available for separate local checks. After the second boot, the project’s VirtualBox checks now require OpenBSD to shut itself down before the test harness can force a power-off. When VirtualBox briefly refuses a status request as the guest releases its console, the check retries that request and still requires the Powered Off state. The VirtualBox tests use the documented controller and memory, and the Xfce check records installed packages and distinct desktop and terminal screenshots. |

## File map

Each link names one tracked file relative to the repository root.

### Repository guides, notices, and screenshot

| File | Purpose |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Directs every repository change to this maintenance guide. |
| [`BETTER_AGENTS.md`](BETTER_AGENTS.md) | Records the repository directives, their history and rationale, and the purpose of each tracked file. |
| [`README.md`](README.md) | Public download index for all four editions, with VirtualBox settings, screenshots, troubleshooting, and explanations of the build and its verification. |
| [`LICENSE`](LICENSE) | Unlicense text for the project’s original work. |
| [`THIRD-PARTY-NOTICES.txt`](THIRD-PARTY-NOTICES.txt) | Explains the separate licenses of the software in the disk and identifies the project as independent. |
| [`.gitignore`](.gitignore) | Excludes Python bytecode, the build directory, QCOW2 and VDI images, and compressed archives from ordinary Git adds. |
| [`images/xfce.png`](images/xfce.png) | Historical screenshot of Xfce in VirtualBox 7.2.22. The README uses the screenshot published with each edition. |
| [`docs/virtualbox/disk-on-sata-port-0.png`](docs/virtualbox/disk-on-sata-port-0.png) | Shows the installed disk attached to SATA port 0 in the VirtualBox 7.2.22 settings window. |
| [`docs/virtualbox/choose-existing-disk.png`](docs/virtualbox/choose-existing-disk.png) | Shows the existing-disk controls and Finish button in the VirtualBox 7.2.22 creation window. |
| [`docs/verification.md`](docs/verification.md) | Records the independent VirtualBox Manager walkthrough and the SHA-256 comparison of downloaded ZIPs. |

### GitHub Actions workflows

| File | Purpose |
| --- | --- |
| [`.github/workflows/build.yml`](.github/workflows/build.yml) | Manually builds Xfce, optionally restores a checkpoint, tests the exported VDI in QEMU and VirtualBox, and publishes ZIP archives. Keeps only the compressed release files if publication fails. |
| [`.github/workflows/refresh.yml`](.github/workflows/refresh.yml) | Resets both passwords on a new Xfce disk derived from a verified ZIP release. Tests it in QEMU and VirtualBox before publication. |
| [`.github/workflows/legacy-proof.yml`](.github/workflows/legacy-proof.yml) | Checks a selected Xfce archive and the extracted VDI, then tests a separate copy in VirtualBox without publishing any files. |
| [`.github/workflows/prepare.yml`](.github/workflows/prepare.yml) | Installs GNOME, Plasma, and cwm packages in separate jobs and retains verified checkpoints for two days. Runs only on request. |
| [`.github/workflows/release.yml`](.github/workflows/release.yml) | Manually verifies and publishes one or all of GNOME, Plasma, and cwm from their checkpoints. Requires the full VirtualBox test before publication and runs optional 4096 MB trials. |
| [`.github/workflows/repackage.yml`](.github/workflows/repackage.yml) | Retrieves and checks the source archive, tests a private copy of the installed disk in VirtualBox, and saves the results and original disk hash. |
| [`.github/workflows/release-zips.yml`](.github/workflows/release-zips.yml) | Matches a named edition to its successful VirtualBox run, retrieves the same original VDI, and publishes a verified ZIP prerelease from the working branch. |

### Packaging all four desktops

| File | Purpose |
| --- | --- |
| [`collection/editions.json`](collection/editions.json) | Lists the original release, download hashes and VirtualBox settings for each desktop. |
| [`collection/original-disks.json`](collection/original-disks.json) | Records the original VDI’s filename and SHA-256 for each edition so another maintainer can confirm the disk’s identity. |
| [`collection/update_readme.py`](collection/update_readme.py) | Checks a release’s successful public download audit and original disk hash, then fills in the README links and download sizes for that edition. |
| [`collection/refresh.py`](collection/refresh.py) | Retrieves and checks a source archive, then coordinates testing and repackaging of the existing disk. |
| [`collection/verify.sh`](collection/verify.sh) | Installs the verification tools, runs the edition’s VirtualBox checks and confirms the inventory, report and screenshots are present. |
| [`collection/guide.py`](collection/guide.py) | Writes the self-contained instructions for the chosen edition and names the exact disk to attach. |
| [`collection/package.sh`](collection/package.sh) | Creates and tests the ZIP archive, checks the extracted VDI and prepares accompanying download files. |
| [`collection/publish.sh`](collection/publish.sh) | Prepares the GitHub release notes, uploads the files and verifies the uploaded assets before publication. |
| [`collection/audit.py`](collection/audit.py) | Downloads the public release parts, checks their hashes and accompanying files, and compares the extracted disk with the tested original. |
| [`collection/MakeSplitZip.java`](collection/MakeSplitZip.java) | Write split ZIP64 archives directly, including a compressed disk entry larger than 4 GiB. |
| [`collection/reserve-tag.sh`](collection/reserve-tag.sh) | Reserve each trial release tag before packaging. If the branch advances, verify that only documentation changed. |

### Image construction and original Xfce verification

| File | Purpose |
| --- | --- |
| [`build_guest.py`](build_guest.py) | Authenticates the installer ISO, serves installer answers and guest scripts, drives QEMU, and exports a standalone disk after comparing guest-visible sectors when converting. |
| [`make_disk.sh`](make_disk.sh) | Orchestrates the fresh Xfce build, validates checkpoint credentials, verifies the exported VDI, and sends the verified disk to the common packaging script. |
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
| [`editions/legacy-proof.py`](editions/legacy-proof.py) | Runs the original Xfce verification routine against a disposable copy of the released VDI under VirtualBox at 3072 MB of RAM and 64 MB of video memory. |
| [`editions/get-xfce.sh`](editions/get-xfce.sh) | Downloads an Xfce ZIP, checks the parts and disk, and recovers the initial credentials if an early release included them. |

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

The `collection/audit.py` script downloads every published ZIP part without signing in. It checks all six filenames, the download checksums, both copies of the guide and image information, and the extracted disk against its recorded SHA-256. The ZIP release workflow must pass this public download check.

The Xfce ZIP uses [run 48839881328](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48839881328), which passed after the shutdown check learned to wait for VirtualBox to release its console. For GNOME, Plasma and cwm, [run 48838236784](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48838236784) verified guest shutdown as well as both boots. These tests used copies of the original disks.

## Test results from December 11, 2026

All four editions passed startup, graphical use, reboot and shutdown in VirtualBox. Every public ZIP was downloaded and checked independently. The SHA-256 of each VDI matched its original. The graphical setup walkthroughs also passed for all four editions.

| Task | Run |
| --- | --- |
| Original two-boot checks (all passed) | [48837030144](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48837030144) |
| Guest shutdown tests | [48838236784](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48838236784) |
| Targeted shutdown retry | [48839881328](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48839881328) |
| ZIP creation and anonymous download audit | [48839986151](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48839986151) |
| ZIP audit for the targeted retry | [48840507647](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48840507647) |

## December 14, 2026 — Publishing the approved ZIP files

Alfredo authorized immutable releases of the exact ZIPs checked on December 11. The disk, the archive, every numbered part and the accompanying files must keep their original bytes. The last link in the printed guide reflects the address in use when the archive was made. The release notes, `collection/guide.py` and `collection/publish.sh` now direct readers to the public guide. The README has a linked table of contents and links to the two companion projects.

### Files used for this publication

| File | Purpose |
| --- | --- |
| `collection/verified-releases.json` | Name the approved source release, the successful download check, the new tag, and the size in bytes and SHA-256 of every file. |
| `collection/promote.py` | Verify each source and the disk inside the ZIP, copy the files unchanged, compare the draft against the recorded checksums and verify the published download. |
| `.github/workflows/publish-verified.yml` | Reserve the approved tags, then publish and check each edition separately. Only an explicit publication commit can start these jobs. |

### Publication and verification

[Run 49207205704](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/49207205704) reserved the release tags at `2bd7356d9c686db9b6bae99e402910e27e7eddb8`. The first attempt verified the original disks and created the drafts. GitHub did not list the new drafts immediately. Retrying the affected jobs in the same run reused those drafts. The release script now waits for GitHub to list a new draft and report all upload checksums before it continues.

All four releases are immutable. The 40 uploaded files matched the original names, sizes and SHA-256 checksums. Downloading the six ZIP files and numbered parts without signing in reproduced all four original disk checksums. We left the operating systems and archives unchanged. The [verification record](docs/verification.md) and [setup guide](README.md) link to the published copies. `collection/update_readme.py` recognizes the approved release for each disk so refreshing the table keeps those links.

### Future editions

Prepare and check new trial ZIPs separately. For a promotion, review each edition in `collection/verified-releases.json`. Use a fresh tag for each new release. Record the trial release tag and identifier, the successful download job number and every file’s size and SHA-256 checksum. Preserve the order of the editions. The script marks the first edition as the latest release on GitHub. Commit the reviewed list and the recovery instructions before requesting publication.

On the designated working branch, a commit that changes the release list, publication script or publication workflow can start the jobs. Begin the commit message with `Publish the verified VirtualBox ZIP files` only after Alfredo authorizes publication. Record the run number here. If a job fails, inspect the tag, draft and uploaded checksums before retrying only that job. Never move a published tag. Update the public guide and verification record after the downloads pass. Check every download link before advancing `main`.

### Checks before promotion

The link checks covered every archive part, release page, screenshot and relative link in the guides. The README updater reproduced the same public links from both the old and new tables and rejected a simulated change in file size. The publication tests covered a delayed draft, a missing draft and a retry of an already published release. The remaining step is to confirm that `main` is an ancestor of the approved revision, advance it without forcing the update, and compare the two remote branch positions.
