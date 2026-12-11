# Independent checks of the OpenBSD downloads

These checks took place on December 11, 2026. The setup walkthrough used Oracle VirtualBox 7.2.22 r175245 on Debian 13 for x86-64. The test computer ran Debian kernel 6.12.117 in QEMU using software emulation. Xvfb provided an X11 display for the English VirtualBox Manager.

For each edition marked **Passed** under **Settings walkthrough**, the reviewer created a new machine in the graphical interface, chose an existing test disk, clicked **Finish**, and moved the disk from IDE to SATA port 0. After the reviewer clicked **OK**, VirtualBox reported the expected operating system profile, base memory, processor count, firmware, USB tablet, USB controller, graphics controller, video memory, 3D setting, and network adapter. Each machine remained powered off. The walkthrough used empty example disks. The separate desktop tests start copies of the installed systems.

The original SHA-256 values come from the editions that readers could download before the packaging changes. A value in the final column means the reviewer independently downloaded every part of the new public ZIP without signing in, checked every part against the published checksums, and calculated the SHA-256 of the extracted virtual disk. The ZIP also contained the five accompanying files. The instructions and disk information inside the ZIP matched the copies on its release page. If a row says only “Package contents checked,” the public archive lists the correct files and original disk checksum. The complete download has not yet been independently verified.

| Edition | Original VDI SHA-256 | Settings walkthrough | VDI SHA-256 from the new public ZIP |
| --- | --- | --- | --- |
| OpenBSD 8.0 with Xfce | [`f0ed99f2e89fef5bca1121c6588c1fab2ffbe79488dcd2d2c996b3c67d9926a2`](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/openbsd-8.0-xfce-public-45953251746-1) | Passed | Package contents checked |
| OpenBSD 8.0 with GNOME | [`91262ab68890eb0efe202c1bf9971bbf11d8334b8476330b9d6ec81db061089e`](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/openbsd-8.0-gnome-46052866705-1) | Passed | Package contents checked |
| OpenBSD 8.0 with KDE Plasma | [`e87a86c7f2a83cfa5f380416d037d3da8f59700f5f594116a8220cfee6f50c09`](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/openbsd-8.0-plasma-46052053042-1) | Passed | Package contents checked |
| OpenBSD 8.0 with cwm | [`abba0a29ffe7c4b14a619fdbde3c8e50c3a6dfd7667f3ac7b2b1c11aa3be4334`](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/openbsd-8.0-cwm-46047375931-1) | Passed | Package contents checked |
