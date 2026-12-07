"""SW-007: deterministic plant and interface harness. All dynamics are assumptions."""
from dataclasses import dataclass, replace
from controller import Controller, Inputs, Signal, Feedback, COMMAND_LIMIT, SHUTDOWN_LIMIT

CAPACITY = 10.0
QMAX = 10.0
NORMAL_STOP = 80.0
HH = 90.0
LOWER = 79.0


@dataclass
class Plant:
    volume: float = 7.899
    flow_m3h: float = QMAX
    hh_threshold: float = HH
    recognition_delay: int = 0
    command_delay: int = 0
    pump_delay: int = 4
    valve_delay: int = 6
    tail: float = 0.0  # finite lumped post-response volume, not sustained flow
    pump_running: bool = False
    valve_open: bool = False
    pump_failed: bool = False
    valve_failed: bool = False
    forced_flow: bool = False
    sis_power: bool = True
    drive_energy: bool = True
    air_ok: bool = True
    now: int = 0
    hh_since: int | None = None
    stop_requested: int | None = None
    command_at: int | None = None
    safe_at: int | None = None
    tail_added: bool = False
    loss_at: int | None = None
    power_interrupted: bool = False

    @property
    def level(self):
        return round(self.volume / CAPACITY * 100, 10)

    @property
    def sustained_flow(self):
        # Conservative envelope: either failed path can permit continued flow
        # (e.g. pressure source/backdrive/leak). No single-path success credit.
        return self.pump_running or self.valve_open or self.forced_flow

    @property
    def safe(self):
        return not self.pump_running and not self.valve_open and not self.sustained_flow

    def sample(self):
        if self.level >= self.hh_threshold:
            if self.hh_since is None:
                self.hh_since = self.now
        else:
            self.hh_since = None
        wet = self.hh_since is not None and self.now - self.hh_since >= self.recognition_delay
        return Inputs(hh=Signal(16 if wet else 8, self.now),
                      lower=Signal(16 if self.level >= LOWER else 8, self.now),
                      feedback=Feedback(not self.pump_running, not self.valve_open,
                                        not self.sustained_flow, self.now),
                      sis_power=self.sis_power, drive_energy=self.drive_energy, air_ok=self.air_ok)

    def request(self, outputs):
        if outputs.run and outputs.open and self.sis_power and self.drive_energy and self.air_ok:
            self.pump_running = self.valve_open = True
            self.stop_requested = self.command_at = self.safe_at = None
            self.tail_added = False
        elif self.stop_requested is None and not self.safe:
            self.stop_requested = self.now
        self._events()

    def _events(self):
        # Power loss acts without a controller scan. Air loss locally closes the
        # valve; drive loss locally stops the pump. The other path requires SIS.
        if not self.sis_power:
            self.power_interrupted = True
        if not (self.sis_power and self.drive_energy and self.air_ok):
            if self.loss_at is None:
                self.loss_at = self.now
        else:
            self.loss_at = None
        if self.stop_requested is not None and self.now >= self.stop_requested + self.command_delay:
            if self.command_at is None:
                self.command_at = self.now
        origins_p = [t for t in (self.command_at, self.loss_at if not self.sis_power or not self.drive_energy else None) if t is not None]
        origins_v = [t for t in (self.command_at, self.loss_at if not self.sis_power or not self.air_ok else None) if t is not None]
        if origins_p and self.now >= min(origins_p) + self.pump_delay and not self.pump_failed:
            self.pump_running = False
        if origins_v and self.now >= min(origins_v) + self.valve_delay and not self.valve_failed:
            self.valve_open = False
        if self.safe and (self.stop_requested is not None or self.loss_at is not None) and self.safe_at is None:
            self.safe_at = self.now
            if not self.tail_added:
                self.volume = round(self.volume + self.tail, 12)
                self.tail_added = True

    def advance(self, seconds=1):
        for _ in range(seconds):
            self._events()
            if self.sustained_flow:
                self.volume = round(self.volume + self.flow_m3h / 3600, 12)
            self.now += 1
            self._events()


class Rig:
    """1 s cycle: update plant, sample feedback, scan, apply output intent."""
    def __init__(self, plant=None):
        self.plant = plant if plant is not None else Plant()
        self.controller = Controller()

    def scan(self, *, bpcs=True, **changes):
        p = self.plant
        if p.sis_power and p.power_interrupted:
            self.controller = Controller()  # reinitialization after supply interruption
            p.power_interrupted = False
        i = p.sample()
        if bpcs and p.level >= NORMAL_STOP:
            i = replace(i, stop=True)
        out = self.controller.scan(p.now, replace(i, **changes))
        p.request(out)
        return out

    def start(self):
        self.scan()
        self.plant.advance()
        self.scan(reset=True)
        self.plant.advance()
        self.scan(start=True)


def budget_ok(recognition_volume, command_seconds, physical_seconds, tail, final_volume, *,
              recognition_delay=18, hh_transition=90.5, flow_m3h=QMAX):
    """Acceptance oracle, not a controller diagnostic; tolerates float rounding."""
    eps = 1e-8
    return (0 <= recognition_delay <= 18 and hh_transition <= 90.5
            and 0 <= flow_m3h <= QMAX and recognition_volume <= 9.10 + eps and command_seconds <= COMMAND_LIMIT
            and physical_seconds <= SHUTDOWN_LIMIT and tail <= 0.05 + eps
            and final_volume <= 9.35 + eps and final_volume <= 9.5 + eps)
