"""TOPS-SW-001 v1.0 | SW-001/003/005/006 | academic model, not deployable SIS."""
from dataclasses import dataclass
from math import isfinite
from enum import Enum

AGE_LIMIT = 2.0
COMMAND_LIMIT = 5.0
SHUTDOWN_LIMIT = 72.0


class Mode(Enum):
    INHIBITED = 'Inhibited'
    READY = 'Ready'
    FILLING = 'Filling'
    TRIPPED = 'Tripped'
    MAINTENANCE = 'Maintenance'
    FAILED_SHUTDOWN = 'Failed shutdown'


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and isfinite(value)


def fresh(stamp, now):
    return number(stamp) and 0 <= now - stamp <= AGE_LIMIT


@dataclass(frozen=True)
class Signal:
    ma: float | None = 8.0
    stamp: float | None = 0.0
    quality: bool = True


def decode(signal, now):
    """False=dry, True=wet, None=invalid. Inclusive received-current bands."""
    if signal is None or signal.quality is not True or not fresh(signal.stamp, now) or not number(signal.ma):
        return None
    if 5.5 <= signal.ma <= 10.5:
        return False
    if 13.5 <= signal.ma <= 18.5:
        return True
    return None


@dataclass(frozen=True)
class Feedback:
    stopped: bool | None = True
    closed: bool | None = True
    no_sustained_flow: bool | None = True
    stamp: float | None = 0.0
    quality: bool = True
    contradictory: bool = False  # e.g. inconsistent position contacts


def feedback_valid(fb, now):
    return (fb is not None and fb.quality is True and fb.contradictory is False
            and fresh(fb.stamp, now) and all(type(v) is bool for v in
            (fb.stopped, fb.closed, fb.no_sustained_flow)))


@dataclass(frozen=True)
class Inputs:
    hh: Signal | None = Signal()
    lower: Signal | None = Signal()
    feedback: Feedback | None = Feedback()
    lower_dry_upper_pp: float | None = 79.5  # assumed documented bound, not a reading
    sis_power: bool = True
    drive_energy: bool = True
    air_ok: bool = True
    protection_ok: bool = True
    cause_resolved: bool = True
    diagnosed_fault: bool = False
    maintenance: bool = False
    bypass: bool = False
    managed_energy: bool = False
    restored: bool = True
    proof_ok: bool = True  # False or None: failed, overdue or unknown
    reset: bool = False
    start: bool = False  # fresh BPCS/operator request
    manual_start: bool = False
    stop: bool = False
    manual_stop: bool = False
    acknowledge: bool = False
    indication_power: bool = True


@dataclass(frozen=True)
class Status:
    available: bool
    trip: bool
    fault: bool
    failed_shutdown: bool
    maintenance: bool
    bypass: bool
    unconfirmed: bool
    hh_demand: bool


@dataclass(frozen=True)
class Outputs:
    run: bool
    open: bool
    permission: bool
    mode: Mode
    latch: bool
    test_permitted: bool
    energized: bool
    status: Status | None
    shutdown_since: float | None


class Controller:
    """One deterministic scan. No plant state, true volume or wall-clock input."""
    def __init__(self):
        self.mode = Mode.INHIBITED
        self.latch = True
        self.failed = False
        self.shutdown_since = None
        self.previous_reset = True  # boot inputs cannot be fresh
        self.previous_start = True
        self.powered = False

    def scan(self, now, i):
        hh, lower = decode(i.hh, now), decode(i.lower, now)
        valid_fb = feedback_valid(i.feedback, now)
        isolated = valid_fb and i.feedback.stopped and i.feedback.closed and i.feedback.no_sustained_flow
        power = i.sis_power is True
        energy = power and i.drive_energy is True and i.air_ok is True
        fault = (hh is None or lower is None or (hh is True and lower is False)
                 or not valid_fb or i.diagnosed_fault is not False or not energy
                 or i.protection_ok is not True)
        disabled = i.maintenance is not False or i.bypass is not False
        healthy = not fault and not disabled and i.restored is True and i.proof_ok is True
        start = i.start is True or i.manual_start is True
        reset = i.reset is True
        fresh_start = start and not self.previous_start and self.powered and power
        fresh_reset = reset and not self.previous_reset and self.powered and power
        # Unknown request state is not evidence that a held command was released.
        self.previous_start = i.start is not False or i.manual_start is not False
        self.previous_reset = i.reset is not False
        boot = not self.powered or not power
        if boot:
            self.mode, self.latch = Mode.INHIBITED, True
        self.powered = power
        stop = i.stop is not False or i.manual_stop is not False
        bound_ok = number(i.lower_dry_upper_pp) and 0 <= i.lower_dry_upper_pp < 80
        guard = (healthy and hh is False and lower is False and bound_ok
                 and isolated and i.cause_resolved is True)
        # Supervise prior shutdown before accepting any reset/start. Confirmation
        # at the exact deadline is accepted; failure is retained until valid reset.
        if self.shutdown_since is not None and now - self.shutdown_since >= SHUTDOWN_LIMIT and not isolated:
            self.failed = True
            self.latch = True
        if disabled:
            self.mode, self.latch = Mode.MAINTENANCE, True
        elif not power:
            self.mode, self.latch = Mode.INHIBITED, True
        elif hh is True or fault:
            self.mode, self.latch = Mode.TRIPPED, True
        elif not healthy:
            self.mode, self.latch = Mode.INHIBITED, True
        elif self.latch:
            if self.mode is Mode.MAINTENANCE:
                self.mode = Mode.INHIBITED
            if fresh_reset and guard and not stop:
                self.latch, self.failed, self.mode = False, False, Mode.READY
        elif stop:
            self.mode = Mode.READY
        elif self.mode is Mode.READY and fresh_start and i.reset is False and guard:
            self.mode = Mode.FILLING
        if self.failed and power and not disabled:
            self.mode = Mode.FAILED_SHUTDOWN
        # Stop dominates even if issued during a trip; no transition above can
        # grant filling with a concurrent stop or reset.
        run = self.mode is Mode.FILLING and healthy and not self.latch and not stop and hh is False
        if run:
            self.shutdown_since = None
        elif self.shutdown_since is None:
            self.shutdown_since = now
        # If maintenance is requested during filling, disablement is not permitted
        # until confirmed isolation and managed energy. This is permission only.
        test_permitted = (power and i.maintenance is True and isolated and i.managed_energy is True and not run)
        status = Status(healthy and not self.failed, self.latch, fault, self.failed,
                        i.maintenance is not False, i.bypass is not False,
                        not run and not isolated, hh is True)
        return Outputs(run, run, run, self.mode, self.latch, test_permitted,
                       power, status if power and i.indication_power is True else None,
                       self.shutdown_since)
