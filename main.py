#!/usr/bin/env python3
"""The Printer Excuse Open — R3 FINAL entry.

Writes a single one-line excuse for why the printer never works exactly
when you need it most, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when set). Standard library only; deterministic output.
"""

import os

# Twelve fresh one-line variants, written for round 3. Every variant is a
# single spoken line: a deadline anchor up front, then a reversal that
# SHOWS the failure instead of describing it. No paper jam, no toner, no
# error code, no "blinked", no "out of paper", no gloss after the punchline.
VARIANTS = [
    # V01 — FINAL. Reversal + callback: the printer hands back proof the
    # deadline already moved to yesterday. The deadline itself is the twist.
    "I hit print at 8:59 for a 9 a.m. deadline and the printer handed me "
    "a perfect copy of the email saying the deadline moved to yesterday.",
    # V02 — Reversal: the printer prints a resignation letter nobody wrote.
    "I hit print at 8:59 for a 9 a.m. deadline and the printer printed my "
    "resignation letter, and I never wrote one.",
    # V03 — Out-of-stock frame: the printer bills me for its own repair.
    "I hit print at 8:59 for a 9 a.m. deadline and the printer printed a "
    "receipt for its own repair, due yesterday.",
    # V04 — Escalation: the agenda for my own leaving party.
    "I hit print at 8:59 for a 9 a.m. deadline and the printer printed the "
    "agenda for my own leaving party.",
    # V05 — Named object, uncanny signature: my contract, already signed.
    "I hit print at 8:59 for a 9 a.m. deadline and the printer handed me "
    "my contract with my own signature already on the last page.",
    # V06 — Callback: one page, a form to report the printer itself.
    "I hit print at 8:59 for a 9 a.m. deadline and the printer printed one "
    "page: a form to report the printer.",
    # V07 — Time callback: the timesheet clocks me out at 8:59.
    "I hit print at 8:59 for a 9 a.m. deadline and the printer printed my "
    "timesheet, clocking me out at 8:59.",
    # V08 — Callback: the IT ticket about the printer, printed by it.
    "I hit print at 8:59 for a 9 a.m. deadline and the printer printed the "
    "IT ticket I had been meaning to file about the printer.",
    # V09 — Named object, wrong-document escalation: my own parking ticket,
    # timed 8:59 — the time anchor itself becomes the punchline.
    "I hit print at 8:59 for a 9 a.m. deadline and the printer printed a "
    "parking ticket for my own car, timed 8:59.",
    # V10 — Consequence in money: a payslip deduction labelled printer.
    "I hit print at 8:59 for a 9 a.m. deadline and the printer printed my "
    "payslip with a deduction labelled printer.",
    # V11 — Wrong-document escalation: a boarding pass for a missed flight.
    "I hit print at 8:59 for a 9 a.m. deadline and the printer printed my "
    "boarding pass for the flight I missed in 2019.",
    # V12 — Escalation: minutes of the meeting where they decided to sack me.
    "I hit print at 8:59 for a 9 a.m. deadline and the printer printed the "
    "minutes of the meeting where they decided to sack me.",
]

ENTRY = VARIANTS[0]


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
