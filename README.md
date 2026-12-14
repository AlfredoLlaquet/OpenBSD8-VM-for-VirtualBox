# OpenBSD 8 desktops for VirtualBox

Created and directed by **Alfredo Llaquet-Alsina**. Implemented by **ChatGPT**.

Choose Xfce, GNOME, KDE Plasma or cwm. Each edition comes with OpenBSD 8.0 and one desktop already installed. Download a virtual hard disk and start the installed system in a window on your computer. Each edition is a separate download.

**Also in this collection** · [FreeBSD desktops](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox) · [Other BSD desktops](https://github.com/AlfredoLlaquet/OtherBSD-VM-for-VirtualBox)

## Contents

- [Choose your desktop](#choose-your-desktop)
- [Download and extract your virtual disk](#download-and-extract-your-virtual-disk)
- [Create your virtual machine](#create-your-virtual-machine)
- [Configure your virtual machine](#configure-your-virtual-machine)
- [Start your virtual machine](#start-your-virtual-machine)
- [Sign in and change your passwords](#sign-in-and-change-your-passwords)
- [Using your edition](#using-your-edition)
  - [Xfce](#xfce)
  - [GNOME](#gnome)
  - [KDE Plasma](#kde-plasma)
  - [cwm](#cwm)
- [Shut down your virtual machine](#shut-down-your-virtual-machine)
- [Troubleshooting](#troubleshooting)
  - [Black application windows in GNOME](#black-application-windows-in-gnome)
- [About the Author](#about-the-author)
- [Nerd Section](#nerd-section)
  - [How the image is prepared and verified](#how-the-image-is-prepared-and-verified)
    - [An unattended installation from signed media](#an-unattended-installation-from-signed-media)
    - [What must finish before the power goes off](#what-must-finish-before-the-power-goes-off)
    - [Making VirtualBox prove that someone can use the desktop](#making-virtualbox-prove-that-someone-can-use-the-desktop)
  - [Reading the disk from inside OpenBSD](#reading-the-disk-from-inside-openbsd)
  - [From the login window to the four desktops](#from-the-login-window-to-the-four-desktops)
  - [A small X11 desktop you can take apart](#a-small-x11-desktop-you-can-take-apart)
  - [Hardware, networking, and the identity of a copy](#hardware-networking-and-the-identity-of-a-copy)
  - [Checking the copy you downloaded](#checking-the-copy-you-downloaded)
  - [Maintaining the downloads](#maintaining-the-downloads)
  - [License](#license)

## Choose your desktop

You’ll need a 64-bit Intel or AMD computer. If you don’t already have [VirtualBox](https://www.virtualbox.org/wiki/Downloads), install it on that computer first. These disks cannot run in VirtualBox on an Apple silicon Mac or an Arm-based Windows PC. The instructions below use the English menus in VirtualBox 7.2.22. The RAM and processor settings are for one running machine.

| Edition | Desktop | RAM (MB) | Processors | Download size | Download |
| --- | --- | ---: | ---: | ---: | --- |
| OpenBSD 8.0 Xfce | Xfce with the Applications menu and Thunar file manager | 3072 | 2 | 1.50 GB | [ZIP](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/download/virtualbox-2026.12.14-xfce/OpenBSD-8.0-Xfce-amd64.zip) |
| OpenBSD 8.0 GNOME | GNOME with the Activities overview and Files | 6144 | 2 | 2.15 GB | [.z01](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/download/virtualbox-2026.12.14-gnome/OpenBSD-8.0-GNOME-amd64.z01) · [ZIP](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/download/virtualbox-2026.12.14-gnome/OpenBSD-8.0-GNOME-amd64.zip) |
| OpenBSD 8.0 KDE Plasma | Plasma with the Dolphin file manager and Konsole terminal | 6144 | 2 | 3.34 GB | [.z01](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/download/virtualbox-2026.12.14-plasma/OpenBSD-8.0-Plasma-amd64.z01) · [ZIP](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/download/virtualbox-2026.12.14-plasma/OpenBSD-8.0-Plasma-amd64.zip) |
| OpenBSD 8.0 cwm | A keyboard-driven desktop with a panel and an on-screen system monitor | 3072 | 2 | 1.85 GB | [ZIP](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/download/virtualbox-2026.12.14-cwm/OpenBSD-8.0-cwm-amd64.zip) |

## Download and extract your virtual disk

1. Choose one edition in the table. Allow room on your computer for both the download and the extracted disk. You can find the extracted disk size under [Using your edition](#using-your-edition). For Xfce or cwm, download the **ZIP** file. For GNOME or KDE Plasma, download **both .z01 and ZIP** from the same row and save them together in one folder.
2. Open the file ending in **`.zip`**. For an archive with numbered parts, use an archive manager that supports split ZIP files, such as [7-Zip](https://www.7-zip.org/). Choose **Extract** and select a permanent folder for the six files inside.
3. In the extracted folder, find the file ending in **`.vdi`**. That is your virtual hard disk. For example, the OpenBSD Xfce disk is named `OpenBSD-8.0-Xfce-amd64.vdi`. Leave the disk in that folder once you attach it to VirtualBox. The accompanying `START-HERE.txt` gives the settings for your edition. The last link in that guide may show changes still being tested. Use this page for the current instructions and screenshots.

On a **FreeBSD host**, you can extract any edition from a terminal. If you don’t have 7-Zip, install it as root with `pkg install 7-zip`. In a terminal in your download folder, run `7zz x OpenBSD-8.0-Xfce-amd64.zip` for OpenBSD Xfce. For a different edition, use the name of its file ending in `.zip`.

You can [check the download and the extracted disk](#checking-the-copy-you-downloaded) against the published checksums. Do this before attaching the disk to VirtualBox. VirtualBox can change the file’s header as soon as you add the disk.

## Create your virtual machine

1. Open **VirtualBox Manager**. Click **Home**, then **Preferences**. Select **Expert** and click **OK**. Expert mode lets you choose an existing disk when you create the machine.
2. On the **Home** toolbar, click **New**. The window that opens has sections you can expand.
3. Under **Virtual machine name and operating system**, enter a **VM Name**, such as **OpenBSD Xfce**. Leave **ISO Image** empty. The disk you extracted already contains the operating system.
4. Choose **BSD** for **OS**, **OpenBSD** for **OS Distribution** and **OpenBSD (64-bit)** for **OS Version**.
5. Expand **Specify virtual hardware**. In **Base Memory**, enter the RAM value from your edition’s row above. In **Number of CPUs**, enter the processor count from the same row.
6. Leave **Use EFI** unchecked.
7. Expand **Specify virtual hard disk**. Select **Use an Existing Virtual Hard Disk File**.
8. Click the **folder button** beside the disk list. In the **Hard Disk Selector** window, click **Add**.
9. Browse to the permanent folder you chose during extraction. Select the **`.vdi`** file and click **Open**.
10. Back in the **Hard Disk Selector**, select that disk and click **Choose**.
11. **Click Finish.** Your new machine appears in VirtualBox Manager. Leave the machine powered off while you set up its hardware.

The OpenBSD Xfce example shows the existing disk selected. **Finish** is in the lower right corner.

![VirtualBox with the existing OpenBSD Xfce disk selected and Finish visible](docs/virtualbox/choose-existing-disk.png)

## Configure your virtual machine

1. Select the machine you just created. Click **Settings** and open **Storage**.
2. Look at the **Devices** list. If the disk is under **Controller: IDE** and there is no SATA controller, click **Add controller**, the leftmost icon below the list. Choose **AHCI (SATA)**.
3. Click the **`.vdi`** under **Controller: IDE** and drag it onto **Controller: AHCI**. Leave the empty optical drive on IDE. If the disk is already on the SATA controller, leave it there.
4. Click the disk in its new location. On the right, **Hard Disk** should show **SATA Port 0**.
5. Open **USB**. Check **Enable USB Controller** and select **USB 1.1 (OHCI) Controller**.
6. Open **System → Motherboard**. Choose **USB Tablet** for **Pointing Device** and check **I/O APIC**. Leave **UEFI** unchecked.
7. Open **Display → Screen**. Select **VMSVGA** for **Graphics Controller**. Set **Video Memory** to **64 MB** for Xfce or **128 MB** for the other three editions. Leave **3D Acceleration** unchecked.
8. Open **Network → Adapter 1**. Check **Enable Network Adapter**. Choose **NAT** in the **Attached to** list and **Intel PRO/1000 MT Desktop (82540EM)** for **Adapter Type**. Check **Virtual Cable Connected**.
9. **Click OK** to save the settings and return to VirtualBox Manager.

Here is the storage setup for OpenBSD Xfce. The disk is under **Controller: AHCI**, and the field on the right shows **SATA Port 0**.

![The OpenBSD Xfce disk attached to SATA Port 0](docs/virtualbox/disk-on-sata-port-0.png)

## Start your virtual machine

Select your machine in VirtualBox Manager and **click Start**. A new window shows OpenBSD starting up. Wait for the sign-in screen. Click inside the window before typing.

## Sign in and change your passwords

All four editions use the same sign-in details. The initial keyboard layout is US English. Enter `desktop` and press **Enter**. Type `OpenSesame` and press **Enter** again.

**Both initial passwords are public.** Change them before you let anyone connect to your virtual machine over a network. First open a terminal inside OpenBSD.

| Edition | How to open a terminal |
| --- | --- |
| Xfce or GNOME | Press **Alt+F2**, type `xterm` and press **Enter**. |
| KDE Plasma | Press **Alt+Space**, type `Konsole` and press **Enter**. |
| cwm | Press **Super+Enter**. Super is the Windows key on a PC keyboard or the Command key on a Mac keyboard. |

In the terminal, press **Enter** after each command or password. When you type a password, the terminal shows no characters.

1. Type `passwd` to change your own password. If asked for the current password, enter `OpenSesame`. Enter your new password twice.
2. Type `su -` to switch to the administrator account, `root`. Enter the initial administrator password, `CheckOut_TheCrumbs.org`.
3. Type `passwd` again. Enter the new administrator password twice.
4. Type `exit` to return to your everyday account.

## Using your edition

### Xfce

Open the applications menu on the panel to start a program. Use **Thunar** to browse your files. To open a terminal, press **Alt+F2**, type `xterm` and press **Enter**.

This edition uses Xfce Session `4.20.4`. The extracted virtual disk initially occupies about **4.73 GB** on your computer. VirtualBox shows a disk capacity of **16.00 GB**. [Release files and verification report](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-xfce)

![OpenBSD with Xfce running in VirtualBox](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/download/virtualbox-2026.12.14-xfce/desktop.png)

### GNOME

Press **Super** (the Windows or Command key) to open the Activities overview. Start typing an application name to find it. **Files** opens your home folder. Search for **Tour** for a guided introduction. To open a terminal, press **Alt+F2**, type `xterm` and press **Enter**.

This edition uses GNOME Shell `49.10p2`. The extracted virtual disk initially occupies about **7.1 GB** on your computer. VirtualBox shows a disk capacity of **48.00 GB**. [Release files and verification report](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-gnome)

![OpenBSD with GNOME running in VirtualBox](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/download/virtualbox-2026.12.14-gnome/desktop.png)

### KDE Plasma

Click the application launcher on the panel or press **Alt+Space** and type the name of a program. **Dolphin** manages your files. **Konsole** opens a terminal. To change the appearance of the desktop, open **System Settings**.

This edition uses Plasma Workspace `6.7.5`. The extracted virtual disk initially occupies about **10.6 GB** on your computer. VirtualBox shows a disk capacity of **48.00 GB**. [Release files and verification report](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-plasma)

![OpenBSD with KDE Plasma running in VirtualBox](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/download/virtualbox-2026.12.14-plasma/desktop.png)

### cwm

Press **Super+P**, type a program name, and press **Enter**. **Super** is the Windows or Command key. The bottom panel shows open windows, the notification area, and the clock. The system monitor shows processor load, memory use and disk usage. The active window has a thin muted-gold border. **Super+F1** opens the shortcut guide inside the VM. After you lock the screen, press **Space** to bring up the password prompt. Type your desktop password and press **Enter**.

| Shortcut | Action |
| --- | --- |
| Super+Enter | Open an xterm terminal. |
| Super+T | Start a tmux session or return to the existing session. |
| Super+E | Open the PCManFM-Qt file manager. |
| Super+M | Open Midnight Commander. |
| Super+B | Open Firefox. |
| Super+L | Lock the screen. |
| Print Screen | Save a screenshot in `~/Pictures/Screenshots`. |
| Alt+Tab | Switch to the next window. Hold **Shift** to go back. |
| Super+F | Switch the active window to full screen or back. |
| Super+W | Close the active window. |
| Super+1 through Super+4 | Show a workspace. |
| Super+Shift+1 through Super+Shift+4 | Move the active window to a workspace. |
| Super+Shift+Q | Log out and return to the sign-in screen. |

OpenBSD 8.0 includes cwm. The extracted virtual disk initially occupies about **6.4 GB** on your computer. VirtualBox shows a disk capacity of **48.00 GB**. [Release files and verification report](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-cwm)

![OpenBSD with cwm running in VirtualBox](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/releases/download/virtualbox-2026.12.14-cwm/desktop.png)

## Shut down your virtual machine

Save your work. If the desktop offers **Shut Down** or **Power Off**, choose that option. You can also shut down any edition from a terminal.

1. Type `su -` and press **Enter**.
2. Enter the `root` password and press **Enter**.
3. Type `shutdown -p now` and press **Enter**.

Wait until VirtualBox Manager shows **Powered Off** before you copy the disk or change the machine’s settings. To use the desktop again, select the machine and click **Start**. Your files and settings are on the virtual disk.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| VirtualBox reports that it found no bootable medium, or an installer starts. | Power off the machine. In **Settings → Storage**, check that the extracted `.vdi` is on SATA port 0 and the optical drive is empty. In **System → Motherboard**, leave **UEFI** unchecked. |
| Startup appears to have stalled. | In the virtual machine’s **Machine** menu, look for a check mark next to **Pause**. If you see one, click **Pause** to resume. VirtualBox can pause more than once during startup. |
| The screen stays black or the desktop never appears after you sign in. | Check the memory and processor count for your edition. With the machine off, open **Settings → Display → Screen**. Check the video memory and turn off **3D Acceleration**. If the problem persists with **VMSVGA**, try **VBoxVGA**. |
| GNOME accepts your password after the screen locks, then immediately locks again. | Once you reach the desktop, open **Settings → Power**. Under **Power Saving** (if shown), turn off **Automatic Screen Blank**. The screen will stay on while the machine is idle. |
| GNOME opens a black window when you start Files, Console or another GTK application. | Try the [GNOME workaround below](#black-application-windows-in-gnome). |
| You cannot move the pointer out of the virtual machine. | Press the **Host** key shown at the bottom of the window. With the machine off, choose **USB Tablet** in **Settings → System → Motherboard → Pointing Device**. |
| OpenBSD rejects a password. | Check **Caps Lock**. The initial keyboard layout is US English. The initial `root` password includes an underscore and a period. |
| The desktop has no Internet access. | In **Settings → Network → Adapter 1**, enable the adapter, choose **NAT**, select **Intel PRO/1000 MT Desktop (82540EM)** and check **Virtual Cable Connected**. |
| VirtualBox says another disk has the same UUID. | VirtualBox already knows a disk with the same identifier. To create a second machine with an independent disk, select the original machine in VirtualBox Manager and use **Clone**. Choose a full clone. |

### Black application windows in GNOME

When GNOME draws the desktop normally but some applications display a black rectangle, try having those applications use the Cairo graphics library.

1. Press **Alt+F2**, type `xterm` and press **Enter**.
2. In the terminal, run `mkdir -p ~/.config/autostart`. Then run `cd ~/.config/autostart`.
3. Create a text file named `gtk-cairo.desktop` in that directory. You can use `vi` or `mg`. If you prefer Nano, run `su root -c "pkg_add nano"`, enter the root password and then run `nano gtk-cairo.desktop`.
4. Enter these five lines, save the file and close the editor.

   ```ini
   [Desktop Entry]
   Type=Application
   Name=Use Cairo for GNOME apps
   Exec=dbus-update-activation-environment GSK_RENDERER=cairo
   OnlyShowIn=GNOME;
   ```

5. Restart OpenBSD and sign in again. Open the application that previously showed a black window.

## About the Author

Alfredo Llaquet-Alsina is a BSD enthusiast and a writer. His literary work is freely available at [www.TheCrumbs.org](https://www.thecrumbs.org/).

## Nerd Section

The [independent verification record](docs/verification.md) identifies the original disks and records the graphical setup walkthrough and separate download checks.

### How the image is prepared and verified

When you open xterm in the Plasma edition, the program itself came from OpenBSD’s installation CD. KWin, installed later from the package collection, draws its window border. The letters you type arrive from a keyboard emulated by VirtualBox. Each piece followed a different path onto your screen. The release test brings them together by typing a command into that very window and checking who received it.

#### An unattended installation from signed media

The build starts with the same `install80.iso` an amd64 machine can boot from. Before starting QEMU, the builder obtains OpenBSD’s `SHA256.sig` and uses `signify` with a copy of the **OpenBSD 8.0 base public key** pinned in the build script. The signature authenticates the list of expected hashes. Hashing the downloaded ISO then establishes that this particular file matches the entry OpenBSD signed. The public key is what lets the builder trust the answer even when the ISO and the checksum list came from the same mirror. [Installer source](build_guest.py) · [OpenBSD installation guide](https://www.openbsd.org/faq/faq4.html) · [signify manual](https://man.openbsd.org/signify.1)

To repeat the check on an OpenBSD system with the trusted 8.0 base key installed, open a terminal in the folder containing `SHA256.sig` and `install80.iso` and run the following command.

```sh
signify -C -p /etc/signify/openbsd-80-base.pub -x SHA256.sig install80.iso
```

On the Ubuntu build host, QEMU presents a virtual amd64 computer to OpenBSD and boots the verified ISO. The build script selects the serial console and gives the installer the address of an answer file served by a temporary HTTP server on the build host. The file tells the installer which disk to use, how to partition it, which accounts to create, and where to find the distribution sets. The answer to that last question is `cd0`. All sets, including the X Window System shipped by OpenBSD as Xenocara, come from the authenticated CD image. That also explains the surprising “Continue without verification” answer in the script. The full install CD omits a separate signed manifest for its embedded sets, and the host has already verified the entire ISO.

Once the installed system boots, two OpenBSD tools take over. `syspatch` applies available signed binary fixes to the base system. `pkg_add` obtains the selected desktop and applications from the OpenBSD 8.0 package collection. An X server, a window manager, and a desktop suite can therefore have different origins even when they appear on the same screen. Xenocara and cwm arrive with the system. GNOME Shell, Plasma Workspace, and Firefox arrive as packages. [Package installation script](guest/packages.sh)

The original **Xfce** disk has its own history. To prepare that release, the project reset the accounts on an existing installation, collected an inventory and packaged the disk in a ZIP file. The same installation ran on FreeBSD 15 and Ubuntu 24.04 hosts with VirtualBox 7.2.22. The Ubuntu test downloaded that public ZIP, verified the archive and disk hashes, signed in through xenodm, opened a terminal, fetched data over HTTPS and rebooted. [Original VirtualBox test](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/46039718550) · [Original screenshot](images/xfce.png)

The distinction between two workflows matters here. [Resetting the passwords](.github/workflows/refresh.yml) boots a temporary overlay and exports a new disk with freshly salted password hashes. [Repackaging the download](.github/workflows/release-zips.yml) lets us replace the instructions inside the ZIP while keeping the existing virtual disk byte for byte. Editing the online guide alone requires neither operation.

#### What must finish before the power goes off

For GNOME, Plasma, and cwm, package installation ends with a powered-off disk in QCOW2, QEMU’s copy-on-write format. The build keeps this **checkpoint** so a change to the login configuration can be tested without downloading the packages again. Configuration writes go into a small copy-on-write disk called an *overlay*. Reads of an unchanged block go to the checkpoint. A write to that block belongs to the overlay. At this stage both files are needed to see the configured system.

One detail matters particularly on OpenBSD. During startup the system relinks its kernel in the background, preparing a newly arranged kernel for the **next** boot. A current boot that looks healthy says little about the file the bootloader will read tomorrow. Before powering down, the provisioning script waits for the relinker, checks its success message, and verifies `/bsd` against `/var/db/kernel.SHA256`. If that check fails, it retries the native relinker once. The script also switches the boot console from the serial port back to `pc0` so the next operator sees OpenBSD in the VM window. [Guest provisioning and kernel checks](guest/provision.sh)

After a clean shutdown, `qemu-img convert` reads the overlay and its backing disk together and writes a standalone VirtualBox Disk Image (VDI) for VirtualBox. `qemu-img compare` then compares what the guest can read at corresponding disk addresses. The QCOW2 and VDI headers describe different formats, so whole-file hashes of those two files would answer the wrong question. Sector comparison establishes that the conversion preserved the virtual disk’s contents. The project takes a SHA-256 hash of the resulting **VDI** for later byte-for-byte checks. [QEMU disk image tools](https://www.qemu.org/docs/master/tools/qemu-img.html) · [Checking the downloaded VDI](#checking-the-copy-you-downloaded)

#### Making VirtualBox prove that someone can use the desktop

The next machine runs **VirtualBox 7.2.22**. It cold-boots an independent copy of the exported VDI. Even registering a disk can update its VDI header. Using a copy lets the test log in, create files, and reboot while the original retains its release checksum. A temporary SSH connection forwarded through the host’s loopback address lets the verifier inspect the guest. The virtual keyboard delivers the keystrokes, and the virtual monitor shows what a person at the console would see. [VirtualBox configuration](editions/vbox.py) · [Desktop verifier](editions/check.py)

Consider Plasma. The verifier types the public account and password at the graphical greeter. It looks for `kwin_x11`, the window manager, and `plasmashell`, which supplies the workspace. Both must belong to `desktop`. It then asks X11 whether a panel window has appeared. A wallpaper can already be visible while that panel is still missing. Inside the session, the verifier opens an xterm and types `tty` and `id -un` into it, redirecting the output to a temporary file. SSH reads back the result. In the original Plasma test the terminal reported `/dev/ttyp1` and the account was `desktop`. The device name is assigned at runtime. What matters is that keystrokes delivered to a graphical window reached that user’s shell.

The same full test checks the address on `em0`, the default route, and an HTTPS fetch from the OpenBSD mirror. It requests a reboot, waits for `kern.boottime` to change, and finds the graphical login window again. After this second boot, the verifier asks OpenBSD to run `shutdown -p now` and waits for VirtualBox to report **Powered Off**. If the guest stalls, the test fails before the host cleans up the machine. The cwm edition also has to open and close PCManFM-Qt with cwm shortcuts and lock and unlock the session. The Xfce test types the username and password into xenodm, checks the Xfce panel and window manager, and opens an xterm in the signed-in desktop. A command in that terminal reports its user name and terminal device. The test also checks that X11 can see the terminal window. [Original Xfce verifier](verify_desktop.py)

The memory trials explain why the download table recommends **6144 MB** for both GNOME and Plasma. At **4096 MB**, GNOME reached the login window but failed to start GNOME Shell for the desktop account within five minutes. One Plasma trial reached the desktop at **4096 MB**. Another displayed the wallpaper without the panel. Both editions passed the full interactive test at **6144 MB**.

The original automated VirtualBox tests used **VBoxVGA** with **128 MB** of video memory. In the [December 11 test of all four disks](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/48837030144), each desktop passed the login, terminal, networking and reboot checks using **VMSVGA**. Xfce used **64 MB** of video memory and the other desktops used **128 MB**. The hardware settings belong to the virtual machine you create on your computer. Changing those settings leaves the downloaded disk untouched until VirtualBox opens it.

### Reading the disk from inside OpenBSD

Consider the three different sizes of the Plasma disk. The download table gives the combined size of its compressed parts. Extract the archive and the VDI occupies 10,604,446,208 bytes on your computer. Boot it and OpenBSD sees a **48 GiB disk**. All three measurements are right. The download is measured in decimal GB (one billion bytes each). The disk capacity is measured in binary GiB (1,073,741,824 bytes each). The dynamically allocated VDI grows as the guest writes to previously unallocated blocks. The virtual capacity is the address space the controller presents to OpenBSD. The Xfce disk has 16 GiB of virtual capacity. GNOME and cwm use the same 48 GiB capacity as Plasma.

The installer uses the whole virtual disk, leaves it unencrypted, sets the time zone to UTC and derives the system name from the edition. For example, `hostname` prints `obsd-xfce` on the Xfce installation. Changing the display name in VirtualBox Manager has no effect on that name inside OpenBSD.

Inside that disk is a master boot record (MBR) with an OpenBSD partition. An OpenBSD *disklabel* subdivides that space into 512 MiB of swap and the filesystems mounted at `/`, `/tmp`, `/var`, `/usr`, `/usr/local`, and `/home`. This becomes practical when an application installer reports that it has run out of space. Most packaged applications live under `/usr/local`. In the Plasma test, that filesystem had 12.4 GiB available, while the root filesystem had 1.7 GiB. Asking `df -h /` whether Firefox will fit is like asking the ground-floor tenant how much room is left in the attic. [OpenBSD disk setup](https://www.openbsd.org/faq/faq14.html)

To see how much space you have and where each filesystem is mounted, run these commands in a terminal inside OpenBSD.

```sh
df -h / /usr/local /home
mount
```

The first command reports the free space on the filesystems containing those paths. The second shows their device names and mount options. In a root shell, `disklabel sd0` shows the partition boundaries, including swap, which never appears in `df`. On a running system, `syspatch -l` lists installed base patches and `pkg_info` lists installed packages.

**Before updating OpenBSD, shut down the virtual machine and back up both the machine folder and the attached VDI.** Keep the backup on another drive. A snapshot on the same physical drive will disappear along with the drive if it fails.

Start the machine again, sign in and open a terminal. Type `su -` and enter your administrator password. Run `syspatch` to update the base system. Follow any instructions to reboot, then return to a root shell and run `pkg_add -u` to update the packages. OpenBSD reads the address of the package mirror from `/etc/installurl`.

### From the login window to the four desktops

The **display manager** presents the greeter, authenticates the user, and launches a session. A **window manager** takes responsibility for the application windows inside that session. A desktop environment can add a panel, a file manager, and services of its own. Knowing which component owns the screen gives you somewhere to look when a login succeeds but the desktop looks incomplete.

| Edition | What happens after authentication |
| --- | --- |
| Xfce | OpenBSD’s xenodm reads `~/.xsession`. The installed launcher starts Xfce with ConsoleKit. `xfwm4` manages the windows and `xfce4-panel` draws the panel. The original inventory records `xfce4-session-4.20.4`. |
| GNOME | GDM starts the packaged GNOME Xorg session. The system message bus starts before GDM. The greeter has its own `_gdm` settings, and the user gets a separate GNOME Shell. This distinction lets the build configure the name prompt at login and the welcome tour on the desktop independently. The inventory records `gnome-shell-49.10p2`. |
| KDE Plasma | xenodm starts `~/.xsession` under the user’s `kde` login class. The script creates a private runtime directory and starts `startplasma-x11` with ConsoleKit and a per-session D-Bus. The session requests software OpenGL and disables KWin compositing for this virtual display. The inventory records matching Plasma Workspace and KWin X11 packages at `6.7.5`. |
| cwm | xenodm starts a short shell script that brings up the panel and other X11 clients, then hands control to OpenBSD’s own cwm. The script is small enough to follow from login to logout. |

D-Bus carries messages between programs. The system bus serves machine-wide services. The session bus gives programs running as the logged-in user a place to discover and talk to one another. In the Plasma startup script, ConsoleKit associates the login with a local session, then `dbus-run-session` supplies the bus for the workspace and its applications. [Desktop startup scripts](guest/edition-desktop.sh) · [GDM configuration](guest/gdm.sh)

### A small X11 desktop you can take apart

Follow **Super+P** in the cwm edition. In `~/.cwmrc` the binding is named `4-p`, where `4` means the Mod4 key mapped to Super. It runs `mvm-launch`, which calls `dmenu_run` with a font and four colors. dmenu suggests executable names from the search path and launches the selection. The panel plays no part in this shortcut. Changing a launcher color and changing the focused window’s gold border therefore take you to two different files. [Window manager bindings](guest/cwm/home/.cwmrc) · [Launcher](guest/cwm/bin/mvm-launch)

At login, the session script loads `~/.Xresources` for xterm, asks GTK applications to prefer dark colors, and paints the wallpaper with feh. The gold seam in that wallpaper is drawn by a few lines of `awk` that write a portable pixmap. tint2 supplies the panel, Conky draws system statistics, dunst displays notifications, and Parcellite remembers clipboard entries inside the guest. Picom combines X11 window surfaces using XRender, with shadows and fading disabled. The final `exec cwm` makes cwm the foreground session process. Quitting it returns you to the greeter. [Session script](guest/cwm/bin/mvm-cwm-session) · [Wallpaper generator](guest/cwm/install.sh)

The visual settings follow the component that reads them. xterm reads its green palette and JetBrains Mono font from X resources. PCManFM-Qt reads the Qt style through `qt6ct`. GTK applications have their own settings, which LXAppearance can help edit. The panel, Conky, and Picom each read a file under `~/.config`. A running guest can show you which font matched with `fc-match "JetBrains Mono"`. The same release report also checks for the Poppler plugin that gives Zathura its PDF support. [Configuration files](guest/cwm/home/.config) · [Keyboard guide](guest/cwm/KEYS.txt)

The Print Screen binding points to another small script. It creates the screenshots directory if necessary and invokes `scrot` with a timestamped PNG name. The rest of the workbench uses ordinary applications you can also run by name. There is Vim in a terminal and Geany in a graphical window, Firefox for the web, mpv for media, and Fastfetch for a one-time system summary beside Conky’s live view. [Screenshot script](guest/cwm/bin/mvm-screenshot)

### Hardware, networking, and the identity of a copy

A VDI carries the installed operating system. VirtualBox supplies the virtual motherboard and attached devices. Legacy BIOS starts the bootloader, the AHCI controller exposes the disk as `sd0`, and OpenBSD recognizes the emulated Intel Ethernet adapter as `em0`. A USB tablet reports absolute positions, so the host can point at a particular spot in the guest. This works with OpenBSD’s own input support. OpenBSD has no Oracle Guest Additions. Shared folders, automatic screen resizing, drag and drop, and clipboard sharing through those additions are unavailable. Use a network service to transfer files. To change the desktop resolution, choose one of the modes offered by the guest’s display driver in the desktop’s display settings. [VirtualBox 7.2 User Guide](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/)

OpenBSD reads `inet autoconf` from `/etc/hostname.em0`. VirtualBox’s NAT supplies a lease and handles outgoing traffic. In the published Plasma test, `ifconfig em0` showed `10.0.2.15` and `route -n get default` showed `10.0.2.2` as the gateway. That address belongs to the guest’s virtual network. Incoming SSH requires a deliberate forwarding rule or a different network configuration. The build removes its saved lease and SSH host keys. Each copy requests a lease and generates its own server keys. Two guests on separate VirtualBox NAT networks can legitimately receive the same private IP address. The `desktop` account belongs to `wheel` for local administration through `su -`. Direct root SSH login is disabled.

### Checking the copy you downloaded

Under [Using your edition](#using-your-edition), find your desktop and follow **Release files and verification report**. In the **Assets** list, download `SHA256SUMS-downloads.txt` to the same folder as your ZIP. That list gives the expected SHA-256 checksum for each part of the download. The `SHA256SUMS` file inside the ZIP gives the checksum for the extracted virtual disk. **Check the disk before attaching it to VirtualBox.** Opening the VDI can change its header, and the guest will write to the disk as soon as it boots.

For example, to check the Xfce download on OpenBSD or FreeBSD, open a terminal in the folder containing the ZIP file and run the first command below. After extracting the archive, open a terminal in the folder containing the VDI and run the second command.

```sh
sha256 OpenBSD-8.0-Xfce-amd64.zip
sha256 OpenBSD-8.0-Xfce-amd64.vdi
```

For another edition, substitute its actual filenames. If the archive spans several files, check every numbered part as well as the final `.zip`. Compare all 64 hexadecimal digits for each file with the matching entry in its checksum list. If a ZIP part fails the check, download that part again. If the ZIP checks pass but the disk checksum differs, extract a fresh copy to an empty folder and check it before opening it in VirtualBox.

On Linux, run `sha256sum -c SHA256SUMS-downloads.txt` in the folder containing the downloaded files. Run `sha256sum -c SHA256SUMS` in the folder containing the extracted disk. On macOS, use `shasum -a 256` followed by the filename. In Windows PowerShell, use `Get-FileHash` followed by the filename and `-Algorithm SHA256`.

The ZIP contains the installed disk, `START-HERE.txt`, `SHA256SUMS`, `IMAGE-INFO.txt`, `LICENSE` and `THIRD-PARTY-NOTICES.txt`. On the release page, `PACKAGES.txt` lists installed package versions, and `verification.txt` records the desktop test. The three screenshots show the login window, the desktop and a terminal. When the workflow runs a separate trial at 4096 MB, it records the result in `4096-MB.txt`. The download checksums establish that the copies you received match this project’s release. OpenBSD’s signature authenticates the installer that started the process.

### Maintaining the downloads

For a fresh Xfce installation, [Build OpenBSD Xfce for VirtualBox](.github/workflows/build.yml) uses a 16 GiB disk and stores an installation checkpoint for a day if a build fails after the package stage. To check a published Xfce archive in VirtualBox without changing the release, give its tag to the [Xfce verification workflow](.github/workflows/legacy-proof.yml).

For GNOME, Plasma and cwm, [Prepare desktop packages](.github/workflows/prepare.yml) retains an edition-specific checkpoint for two days. The [release workflow](.github/workflows/release.yml) accepts that run’s identifier or selects the most recent matching checkpoint on `main`. A later build can receive newer packages. The inventory and test report tell you what the builder actually installed and tested.

To replace the guide inside the ZIP or change the archive format, the [VirtualBox test workflow](.github/workflows/repackage.yml) starts with the releases recorded in [the edition list](collection/editions.json). The [ZIP release workflow](.github/workflows/release-zips.yml) retrieves the successful test and verifies the disk’s name, SHA-256 and hardware settings against its record. The [packaging script](collection/package.sh) checks the ZIP and compares the SHA-256 of the disk extracted from it with the original. The [publication script](collection/publish.sh) checks the uploads before opening the release. A [final check](collection/audit.py) downloads the same files a reader receives and verifies the disk’s SHA-256 again. These checks protect against two separate mistakes. A perfectly readable ZIP can contain the wrong disk. A correct archive can be missing a part on the download page.

The [December 14 publication checks](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox/actions/runs/49207205704) covered all four editions. We copied the tested ZIPs and accompanying files into immutable GitHub releases. GitHub locks the files and tags when we publish each release. We compared the sizes and SHA-256 checksums of all 40 files, then downloaded every public ZIP and checked the extracted disks against [the original disk checksums](collection/original-disks.json).

### License

The project’s original scripts, workflows, configuration, and documentation use the [Unlicense](LICENSE). The operating system and bundled applications retain their individual licenses. [Third-party notices](THIRD-PARTY-NOTICES.txt).
