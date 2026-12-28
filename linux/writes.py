# SPDX-FileCopyrightText: 2026 Priyanshu Rout
# SPDX-License-Identifier: Apache-2.0
"""Print the host register writes that set the chip up, one "address data" (hex) per line.
  writes.py net MAC IP     engine 1 is the network station of eth/ip_echo.twv
  writes.py mouse          engine 1 is the USB mouse of usb/device_ls.twv and engine 2 moves it:
                           a square, 10 steps a side, from its own memory over an engine link"""
import sys

from triweave import Triweave
from triweave.protocols import IpEcho, UsbDevice
from triweave.regs import R_CAPS, ui, uio, uo

SQUARE = [(0, 5, 0)] * 10 + [(0, 0, 5)] * 10 + [(0, -5, 0)] * 10 + [(0, 0, -5)] * 10


class Recorder:
    """A transport that keeps the writes; the only read the drivers make here is CAPS."""
    clock_hz = 60_000_000

    def __init__(self):
        self.log = []

    def write(self, addr, value):
        self.log.append((addr, value & 0xFFFFFFFF))

    def read(self, addr):
        return 3 << 18 if addr == R_CAPS else 0


if __name__ == "__main__":
    rec = Recorder()
    dev = Triweave(rec)
    if sys.argv[1] == "net":
        IpEcho(dev, 1, uo(3), ui(3), bytes.fromhex(sys.argv[2].replace(":", "")),
               bytes(int(x) for x in sys.argv[3].split(".")))
    else:
        UsbDevice(dev, 1, uio(0))
        UsbDevice.play(dev, 2, 1, SQUARE)
    for a, v in rec.log:
        print(f"{a:x} {v:x}")
