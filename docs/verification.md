# Independent checks of the OpenBSD downloads

On December 11, 2026, we checked the [setup instructions](../README.md#create-your-virtual-machine), ran copies of the four installed desktops in VirtualBox and verified the disks extracted from the public ZIP downloads. Each check answered a different question.

## Did VirtualBox save the settings in the guide?

The setup walkthrough used Oracle VirtualBox 7.2.22 r175245 on Debian 13 for x86-64. The test computer ran Debian kernel 6.12.117 in QEMU using software emulation. Xvfb provided an X11 display for the English VirtualBox Manager.

For each edition, the reviewer created a new machine in the graphical interface, chose an existing test disk, clicked **Finish**, and moved the disk from IDE to SATA port 0. After the reviewer clicked **OK**, VirtualBox reported the expected operating system profile, base memory, processor count, firmware, USB tablet, USB controller, graphics controller, video memory, 3D setting, and network adapter. The walkthrough used empty example disks and left each machine powered off.

## Did the installed desktops work?

Separate tests started copies of the installed disks. [All four desktops](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48837030144) passed the sign-in, terminal, networking and reboot checks with the graphics settings in the guide.

The [shutdown test](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48838236784) passed for GNOME, KDE Plasma and cwm. The first Xfce shutdown check failed while VirtualBox was releasing the console. After we changed the test to wait for VirtualBox to finish, [Xfce passed on a new copy](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48839881328). The disk stayed the same.

## Did the downloads contain the tested disks?

Yes. The [Xfce download check](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48840507647) and the [checks for GNOME, KDE Plasma and cwm](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48839986151) downloaded every ZIP part from GitHub without signing in, checked each part against its published checksum and calculated the SHA-256 checksum of every extracted virtual disk. Each ZIP contained the disk and five accompanying files. The instructions and disk information inside each ZIP matched the copies on its release page.

The two checksums in each row match. The first links to the original release. The second links to the release page for the ZIP in the [download table](../README.md#choose-your-desktop).

| Edition | Original disk’s SHA-256 checksum | Settings walkthrough | Extracted disk’s SHA-256 checksum |
| --- | --- | --- | --- |
| OpenBSD 8.0 with Xfce | [`f0ed99f2e89fef5bca1121c6588c1fab2ffbe79488dcd2d2c996b3c67d9926a2`](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/openbsd-8.0-xfce-public-45953251746-1) | Passed | [`f0ed99f2e89fef5bca1121c6588c1fab2ffbe79488dcd2d2c996b3c67d9926a2`](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-xfce) |
| OpenBSD 8.0 with GNOME | [`91262ab68890eb0efe202c1bf9971bbf11d8334b8476330b9d6ec81db061089e`](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/openbsd-8.0-gnome-46052866705-1) | Passed | [`91262ab68890eb0efe202c1bf9971bbf11d8334b8476330b9d6ec81db061089e`](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-gnome) |
| OpenBSD 8.0 with KDE Plasma | [`e87a86c7f2a83cfa5f380416d037d3da8f59700f5f594116a8220cfee6f50c09`](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/openbsd-8.0-plasma-46052053042-1) | Passed | [`e87a86c7f2a83cfa5f380416d037d3da8f59700f5f594116a8220cfee6f50c09`](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-plasma) |
| OpenBSD 8.0 with cwm | [`abba0a29ffe7c4b14a619fdbde3c8e50c3a6dfd7667f3ac7b2b1c11aa3be4334`](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/openbsd-8.0-cwm-46047375931-1) | Passed | [`abba0a29ffe7c4b14a619fdbde3c8e50c3a6dfd7667f3ac7b2b1c11aa3be4334`](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-cwm) |

## Publication on December 14, 2026

The [release checks](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/49207205704) compared all 40 files with the approved downloads, including the six files that make up the four ZIP archives. Their sizes and SHA-256 checksums matched. GitHub marked each published release as immutable. We then downloaded every ZIP without signing in and checked the six files inside each archive. All four extracted disks matched the original checksums above.

The ZIPs retain the printed instructions from December 11. The [public guide](../README.md) has the current links and screenshots. The [release record](../collection/verified-releases.json) lists the size in bytes and SHA-256 checksum of every file in each release.
