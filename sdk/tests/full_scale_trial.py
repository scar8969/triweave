# SPDX-FileCopyrightText: 2026 Priyanshu Rout
# SPDX-License-Identifier: Apache-2.0
"""DALI (1200 bit/s) and NEC infrared at their real durations on the whole-chip model
(a few minutes; not part of the pytest suite). Run: python tests/full_scale_trial.py"""

import time

from triweave import Triweave
from triweave.bench import Bench, attach_model
from triweave.devices import DaliGear, IrReceiver, NecRemote
from triweave.protocols import Dali, NecRx, NecTx
from triweave.regs import ui, uo


def dali():
    dev = Triweave()
    b = attach_model(Bench(), dev.model)
    b.net("tx", uo(1), push_pull=True)
    b.net("rx", ui(3), push_pull=True)
    dl = Dali(dev, 0, uo(1), ui(3))
    g = b.add(DaliGear("tx", "rx", short=5, te=dl.te))
    dl.dapc(5, 0x99)
    r = dl.query(5, 0xA0)
    assert r == 0x99 and g.errors == [], (r, g.errors)
    return f"DALI full scale: TE = {dl.te} clocks (416.7 us), DAPC + QUERY ACTUAL LEVEL -> {r:#x}"


def nec():
    dev = Triweave()
    b = attach_model(Bench(), dev.model)
    b.net("led", uo(1), push_pull=True)
    b.net("ir", ui(3), push_pull=True)
    ir = b.add(IrReceiver("led"))
    remote = b.add(NecRemote("ir"))
    tx, rx = NecTx(dev, 0, uo(1)), NecRx(dev, 1, ui(3))
    remote.send(0x10, 0x5A)
    tx.send(0x04, 0x08)
    got = rx.receive(1)
    while not ir.codes:
        dev.wait(20_000)
    hz = ir.carrier_hz()
    assert got == [(0x10, 0x5A, True)] and ir.codes == [(0x04, 0x08, True)] and not ir.errors
    return (f"NEC full scale: carrier {min(hz):.0f}-{max(hz):.0f} Hz, sent {ir.codes[0][:2]}, "
            f"received {got[0][:2]}")


if __name__ == "__main__":
    for f in (dali, nec):
        t = time.time()
        print(f(), f"({time.time() - t:.0f} s)")
