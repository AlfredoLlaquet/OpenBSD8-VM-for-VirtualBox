#!/usr/bin/env python3
"""Cold-boot a protected VDI, type into its real greeter, and exercise the selected desktop."""
import argparse
from pathlib import Path
import secrets
import shlex
import subprocess
import tempfile
import time

from PIL import Image, ImageFilter, ImageOps

import emulator
import vbox
from remote import Guest, available_port, checked, wait_for

PATH = "export PATH=/bin:/sbin:/usr/bin:/usr/sbin:/usr/X11R6/bin:/usr/local/bin:/usr/local/sbin; "
XSERVER = r"""
export DISPLAY=:0
auth=$(ps axww -o command= | awk '/[X]org |[\/]X :0/ {for(i=1;i<NF;i++) if($i=="-auth") print $(i+1)}')
for cookie in $auth /etc/X11/xenodm/authdir/authfiles/* /var/run/xenodm/authdir/authfiles/* /var/lib/xdm/authdir/authfiles/* /var/db/xdm/authdir/authfiles/*; do
    [ -f "$cookie" ] || continue
    export XAUTHORITY="$cookie"
    xwininfo -root >/dev/null 2>&1 || continue
    break
done
"""
XLOGIN = XSERVER + """xwininfo -root -tree | grep -i '"xlogin"'"""
# This entry lives exclusively in the disposable verification copy. Capture the
# actual session environment when GNOME or Plasma signals XDG autostart readiness.
SESSION_PROBE = r"""#!/bin/sh
set -eu
umask 077
qa="$HOME/.mvm-display-test"
printf '%s\n' "$DISPLAY" > "$qa/display"
printf '%s\n' "${XAUTHORITY:-$HOME/.Xauthority}" > "$qa/authority"
printf '%s\n' "$DBUS_SESSION_BUS_ADDRESS" > "$qa/bus"
touch "$qa/ready"
while [ ! -f "$qa/terminal" ]; do sleep 1; done
exec xterm -geometry 80x24+30+45 -title 'Desktop terminal test'
"""
SESSION_ENTRY = """[Desktop Entry]
Type=Application
Name=VirtualBox desktop verification
Exec=/bin/sh /home/desktop/.mvm-display-test/session
Terminal=false
"""
GDM = r"""
for account in _gdm gdm; do
    uid=$(id -u "$account" 2>/dev/null) || continue
    pgrep -x -u "$uid" gnome-shell && exit 0
done
exit 1
"""
CWM_APPS = """cwm dmenu_run tint2 xterm pcmanfm-qt mc picom conky feh dunst xlock scrot
parcellite tmux lxappearance vim geany firefox zathura mpv fastfetch fc-match"""
PROCESSES = {"xfce": ["xfce4-session", "xfwm4", "xfce4-panel", "xfdesktop"],
             "gnome": ["gnome-shell"], "plasma": ["plasmashell"], "cwm": ["cwm", "tint2", "picom", "conky", "dunst", "parcellite"]}


def processes(programs):
    names = " ".join(programs)
    return f'for p in {names}; do pgrep -x -u "$(id -u)" "$p" >/dev/null || {{ echo "Waiting for $p"; exit 1; }}; done; echo "{names}"'


def verify(args, guest, keyboard, evidence):
    record = [f"{args.system} {args.edition} with {args.memory} MB of RAM and 2 processors."]
    if args.backend == "virtualbox":
        record.append("VirtualBox 7.2.22, VMSVGA with 128 MB of video memory.")
    else:
        record.append("QEMU with an emulated VGA adapter.")
    def save(message):
        record.append(message)
        (evidence / "verification.txt").write_text("\n".join(record) + "\n")
        print(message, flush=True)

    def user(command):
        return guest.run(PATH + command, timeout=35)

    def must(command):
        return checked(user(command), command)

    def until(label, probe, seconds):
        return wait_for(label, probe, time.monotonic() + seconds, pause=4)

    def greeter():
        code = GDM if args.edition == "gnome" else XLOGIN
        return until("Waiting for graphical login", lambda: guest.root(PATH + code, 30), 260)

    def close_activities():
        # During GNOME's overview the shell owns the keyboard grab even if an
        # X11 application is mapped and has X input focus.
        prefix = 'export DBUS_SESSION_BUS_ADDRESS="$(cat "$HOME/.mvm-display-test/bus")"; '
        call = "gdbus call --session --dest org.gnome.Shell --object-path /org/gnome/Shell --method org.freedesktop.DBus.Properties."
        must(prefix + call + "Set org.gnome.Shell OverviewActive '<false>'")
        until("Leaving the GNOME Activities overview",
              lambda: user(prefix + call + "Get org.gnome.Shell OverviewActive | grep -F '<false>'"), 45)

    def snap(name, *, password_prompt=False):
        # GDM replaces the greeter X server during login. VirtualBox can report
        # a disabled framebuffer, or return a black frame, during this transition.
        target = evidence / f"{name}.png"
        deadline = time.monotonic() + 95
        while time.monotonic() < deadline:
            try:
                keyboard.screenshot(evidence / "screen.ppm", target)
                with Image.open(target) as frame:
                    preview = frame.convert("L").resize((240, 160))
                edges = preview.filter(ImageFilter.FIND_EDGES).crop((2, 2, 238, 158))
                if sum(edges.histogram()[20:]) >= 60:
                    if password_prompt:
                        # GDM paints the account's full name above the password
                        # field only after it has started the PAM conversation.
                        ocr = subprocess.run(["tesseract", str(target), "stdout", "--psm", "11"],
                                             capture_output=True, text=True, timeout=10)
                        words = ocr.stdout.lower()
                        if "desktop" not in words and "asswor" not in words:
                            # Read the placeholder itself. On OpenBSD GDM the
                            # account name can legitimately be empty above it.
                            with Image.open(target) as source:
                                w, h = source.size
                                field = source.crop((int(w*.374), int(h*.60), int(w*.525), int(h*.637))).convert("L")
                            field = ImageOps.invert(ImageOps.autocontrast(field))
                            crop = evidence / "login-field.png"
                            field.resize((field.width*4, field.height*4)).save(crop)
                            words = subprocess.run(["tesseract", str(crop), "stdout", "--psm", "7"],
                                                   capture_output=True, text=True, timeout=10).stdout.lower()
                            crop.unlink(missing_ok=True)
                        if "desktop" not in words and "asswor" not in words:
                            time.sleep(2)
                            continue
                    (evidence / "screen.ppm").unlink(missing_ok=True)
                    return
            except (OSError, subprocess.CalledProcessError):
                pass
            keyboard.key("shift")
            time.sleep(3)
        raise RuntimeError(f"No painted {name} screen on the virtual monitor within 95 seconds")

    start = until("Cold boot and SSH authentication", lambda: user("sysctl -n kern.boottime"), 850)
    if must("id -un") != "desktop" or checked(guest.root("id -u", 45), "root login") != "0":
        raise RuntimeError("Initial account verification failed")
    save("Both initial accounts authenticated. " + must("uname -srm"))
    if must("uname -s") != args.system or must("uname -m") != "amd64":
        raise RuntimeError("Unexpected OS or architecture")
    if args.system == "OpenBSD" and must("uname -r") != "8.0":
        raise RuntimeError("Unexpected OpenBSD release")
    if args.system == "FreeBSD" and not must("freebsd-version -u").startswith("15.1-RELEASE"):
        raise RuntimeError("Unexpected FreeBSD release")
    inventory = "pkg_info -q" if args.system == "OpenBSD" else "pkg query '%n-%v'"
    (evidence / "PACKAGES.txt").write_text(must(inventory + " | sort") + "\n")
    save(must("df -h; sysctl hw.physmem"))
    monitor_session = args.edition in ("gnome", "plasma")
    if monitor_session:
        qa = '"$HOME/.mvm-display-test"'
        must(f'umask 077; mkdir -p {qa} "$HOME/.config/autostart" && '
             f'printf %s {shlex.quote(SESSION_PROBE)} > {qa}/session && '
             f'printf %s {shlex.quote(SESSION_ENTRY)} > "$HOME/.config/autostart/mvm-verification.desktop"')
    greeter()
    snap("before-login")
    names = PROCESSES[args.edition].copy()
    if args.edition == "plasma":
        names.append("kwin_x11" if args.system == "OpenBSD" else "kwin_wayland")
    must(f'! pgrep -x -u "$(id -u)" {names[0]} >/dev/null')
    # GDM appears as soon as its process starts. Wait for the interactive greeter.
    if args.edition == "gnome":
        time.sleep(8)
    keyboard.type_text("desktop")
    keyboard.key("ret")
    if args.edition == "gnome":
        snap("password-prompt", password_prompt=True)
    else:
        time.sleep(1.5)
    keyboard.type_text("OpenSesame")
    keyboard.key("ret")
    try:
        save("Graphical login started " + until("Checking the logged-in desktop", lambda: user(processes(names)), 300))
    except RuntimeError:
        print(must('tail -60 "$HOME/.xsession-errors" 2>/dev/null || true'), flush=True)
        raise
    if monitor_session:
        until("Waiting for the desktop autostart phase", lambda: user(f'test -f {qa}/ready'), 200)
        if args.edition == "plasma":
            # The workspace process predates both the visible panel and the end of KSplash.
            panel = r'for win in $(xprop -root _NET_CLIENT_LIST | grep -oE "0x[[:xdigit:]]+"); do xprop -id "$win" _NET_WM_WINDOW_TYPE | grep -q _NET_WM_WINDOW_TYPE_DOCK && exit 0; done; exit 1'
            xenv = f'export DISPLAY="$(cat {qa}/display)" XAUTHORITY="$(cat {qa}/authority)"; '
            until("Waiting for the Plasma panel to appear", lambda: user(xenv + panel), 150)
        else:
            close_activities()
    time.sleep(4)
    snap("desktop")
    if args.smoke:
        save("Lower-memory boot, graphical login and desktop processes passed.")
        return
    if args.edition == "cwm":
        commands = " ".join(CWM_APPS.split())
        save(must(f'for p in {commands}; do command -v "$p" || exit 1; done; '
                  'fc-match -f "%{family}\\n" "JetBrains Mono" | grep -Fi "JetBrains Mono"; '
                  'grep -Eq \'backend[[:space:]]*=[[:space:]]*"xrender"\' "$HOME/.config/picom/picom.conf"; '
                  'find /usr/local/lib -name "*pdf-poppler*" | grep .'))
        keyboard.key("meta_l", "e")
        file_window = """xwininfo -root -tree | grep -iF '"pcmanfm-qt"'"""
        until("Waiting for the PCManFM-Qt shortcut to open a window",
              lambda: guest.root(PATH + XSERVER + file_window, 25), 75)
        time.sleep(1)
        keyboard.key("meta_l", "w")
        until("Closing the file manager through cwm",
              lambda: guest.root(PATH + XSERVER + "! " + file_window, 25), 45)
        keyboard.key("meta_l", "ret")
    elif monitor_session:
        must(f'touch {qa}/terminal')
    else:
        keyboard.key("alt", "f2")
        time.sleep(2)
        keyboard.type_text("xterm")
        keyboard.key("ret")
    until("Checking the terminal launched from the graphical desktop", lambda: user(processes(["xterm"])), 95)
    if args.edition == "gnome":
        close_activities()
    time.sleep(2)
    marker = "/tmp/mvm-proof-" + secrets.token_hex(5)
    probe = f"grep -Fx desktop {marker} >/dev/null && grep '^/dev/' {marker}"
    command = f"tty > {marker} && id -un >> {marker}"
    keyboard.type_text(command)
    keyboard.key("ret")
    time.sleep(2)
    if user(probe).returncode:
        if monitor_session:
            # Explicitly activate the terminal if an overview retained focus.
            focus = Path(__file__).with_name("focus.c").read_text()
            xenv = f'export DISPLAY="$(cat {qa}/display)" XAUTHORITY="$(cat {qa}/authority)"; '
            must(f'printf %s {shlex.quote(focus)} > {qa}/focus.c && '
                 f'cc -I/usr/X11R6/include -I/usr/local/include -L/usr/X11R6/lib -L/usr/local/lib '
                 f'-o {qa}/focus {qa}/focus.c -lX11')
            if args.edition == "gnome":
                close_activities()
            else:
                keyboard.key("esc")
            must(xenv + f'win=$(xwininfo -root -tree | awk \'/"Desktop terminal test"/ {{print $1; exit}}\'); {qa}/focus "$win"')
        else:
            keyboard.key("esc")
            keyboard.key("alt", "tab")
        time.sleep(1)
        keyboard.type_text(command)
        keyboard.key("ret")
    save("Interactive xterm: " + until("Checking the interactive GUI terminal", lambda: user(probe), 45))
    snap("terminal")
    if args.edition == "cwm":
        keyboard.key("meta_l", "l")
        until("Checking xlock", lambda: user(processes(["xlock"])), 40)
        time.sleep(2)
        keyboard.key("spc")
        snap("unlock-prompt")
        keyboard.key("backspace")
        keyboard.type_text("OpenSesame")
        keyboard.key("ret")
        until("Unlock with the desktop password", lambda: user('! pgrep -x -u "$(id -u)" xlock >/dev/null'), 45)
        save("cwm shortcuts launched the file manager and terminal, then locked and unlocked the session.")
    net = ("ftp -V -w 20 -o /dev/null https://cdn.openbsd.org/pub/OpenBSD/8.0/amd64/SHA256"
           if args.system == "OpenBSD" else
           "fetch -T 20 -qo /dev/null https://download.freebsd.org/releases/VM-IMAGES/15.1-RELEASE/amd64/Latest/CHECKSUM.SHA256")
    save(until("Checking DHCP, default route and outgoing HTTPS", lambda:
         user("ifconfig em0 | grep 'inet ' && route -n get default | grep 'gateway:' && " + net), 110))
    guest.root("shutdown -r now", 90)
    new = until("Waiting for a distinct second boot", lambda:
                user(f'b=$(sysctl -n kern.boottime); [ -n "$b" ] && [ "$b" != {shlex.quote(start)} ] && echo "$b"'), 800)
    greeter()
    save(f"Reboot returned to graphical login. First boot {start}. Second boot {new}.")
    if args.backend == "virtualbox":
        requested = guest.root("/sbin/shutdown -p now", 90)
        if requested.returncode not in (0, 255, None):
            checked(requested, "Requesting shutdown from the guest")
        keyboard.wait_for_shutdown()
        save("OpenBSD ran shutdown -p now. VirtualBox then reported Powered Off.")



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--system", choices=["OpenBSD", "FreeBSD"], required=True)
    parser.add_argument("--edition", choices=list(PROCESSES), required=True)
    parser.add_argument("--backend", choices=["virtualbox", "qemu"], required=True)
    parser.add_argument("--memory", type=int, required=True)
    parser.add_argument("--disk", type=Path, required=True)
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    evidence = args.evidence.resolve()
    evidence.mkdir(parents=True, exist_ok=True)
    disk = args.disk.resolve(strict=True)
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        port = available_port()
        guest = Guest(work, port, "OpenSesame", "CheckOut_TheCrumbs.org")
        backend = (vbox.machine(disk, args.system, args.memory, work, port, evidence)
                   if args.backend == "virtualbox" else emulator.machine(disk, "vdi", args.memory, work, port, evidence))
        with backend as control:
            keyboard = control[0] if isinstance(control, tuple) else control
            try:
                verify(args, guest, keyboard, evidence)
            except Exception:
                try:
                    keyboard.key("shift")
                    time.sleep(1)
                    keyboard.screenshot(work / "failure.ppm", evidence / "failure.png")
                except Exception as err:
                    print("Virtual monitor at failure:", str(err), flush=True)
                try:
                    diag = guest.root(PATH + 'ps axww; for f in /var/log/xdm.log /var/log/xenodm.log /var/log/gdm.log /var/log/gdm/*log /var/log/Xorg.0.log /home/desktop/.xsession-errors /home/desktop/.cache/gdm/session.log /var/log/messages; do [ ! -f "$f" ] || { echo "$f"; tail -55 "$f"; }; done', 65)
                    (evidence / "guest-diagnostics.txt").write_text(diag.stdout)
                    print(diag.stdout[-12000:], flush=True)
                except Exception as err:
                    print("Guest diagnostics:", type(err).__name__, flush=True)
                raise


if __name__ == "__main__":
    main()
