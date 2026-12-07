"""Optional console demonstration; no hardware and no external dependencies."""
from plant import Rig
from controller import Signal


def main():
    r = Rig(); r.start(); p = r.plant
    print(f'Normal start: t={p.now}s, volume={p.volume:.6f} m³, pump={p.pump_running}, valve={p.valve_open}')
    while p.level < 80:
        p.advance(); o = r.scan()
    print(f'BPCS stop: t={p.now}s, level={p.level:.5f}%, RUN={o.run}, OPEN={o.open}')
    p.advance(6); print(f'Physical state in model: safe={p.safe}')
    r = Rig(); r.start(); p = r.plant; p.volume = 9.0
    o = r.scan(bpcs=False, start=True, manual_start=True)
    print(f'HH override: {o.mode.value}, RUN={o.run}, OPEN={o.open}, latch={o.latch}')
    p.advance(6); print(f'Modeled safe={p.safe}, volume={p.volume:.6f} m³')
    r = Rig(); r.start(); p = r.plant; p.volume = 9.49
    for _ in range(8):
        p.advance(); o = r.scan(bpcs=False, hh=Signal(8, p.now))
    print(f'Latent stuck-dry HH: RUN={o.run}, fault={o.status.fault}, volume={p.volume:.6f} m³ (unsafe)')


if __name__ == '__main__':
    main()
