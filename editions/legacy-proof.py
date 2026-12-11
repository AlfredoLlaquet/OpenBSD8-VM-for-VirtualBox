"""Exercise the existing, unchanged OpenBSD Xfce download on VirtualBox itself."""
from pathlib import Path
import sys
import tempfile
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_desktop import Guest, available_port, checked, verify
from vbox import machine


def main():
    disk = Path(sys.argv[1]).resolve(strict=True)
    evidence = Path(sys.argv[2]).resolve()
    evidence.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        temp = Path(work)
        port = available_port()
        guest = Guest(temp, port, "OpenSesame", "CheckOut_TheCrumbs.org")
        with machine(disk, "OpenBSD", 3072, temp, port, evidence, video_memory=64) as keyboard:
            verify(guest, keyboard, temp, evidence, "OpenSesame", time.monotonic() + 1800)
            requested = guest.root("/sbin/shutdown -p now", 90)
            if requested.returncode not in (0, 255, None):
                checked(requested, "Requesting shutdown from the guest")
            keyboard.wait_for_shutdown()
    report = evidence / "verification.txt"
    report.write_text("OpenBSD 8.0 with Xfce in VirtualBox 7.2.22, 3072 MB of RAM, "
                      "2 processors, VMSVGA with 64 MB of video memory.\n" + report.read_text()
                      + "OpenBSD ran shutdown -p now. VirtualBox then reported Powered Off.\n")


if __name__ == "__main__":
    main()
