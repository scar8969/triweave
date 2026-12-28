# SPDX-FileCopyrightText: 2026 Priyanshu Rout
# SPDX-License-Identifier: Apache-2.0
"""Triweave SDK: assembler, golden model, chip simulator, host API and protocol drivers for
the Triweave programmable protocol-emulator ASIC (IHP SG13CMOS5L, Tiny Tapeout).

    from triweave import Triweave
    from triweave.protocols import UartTx
    from triweave.regs import uo
    dev = Triweave()                     # simulated chip; Triweave.serial(port) for hardware
    UartTx(dev, eng=0, tx=uo(1), baud=115200).write(b"hello")
"""

from .asm import AsmError, assemble, assemble_file, disassemble
from .chip_model import ChipModel
from .device import Triweave, TriweaveError
from .transport import ModelTransport, SerialTransport

__version__ = "0.2.2"
__all__ = ["Triweave", "TriweaveError", "ChipModel", "ModelTransport", "SerialTransport",
           "assemble", "assemble_file", "disassemble", "AsmError"]
