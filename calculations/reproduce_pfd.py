"""Reproduce the conditional low-demand PFD arithmetic of the TOPS case study.

This is an illustrative calculation, not a component selection or SIL qualification.
Source values and assumed bounds are documented in data/reliability/ and docs/reliability.md.
"""
from decimal import Decimal as D
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
YEAR = D(8760)
FIT = D('1e-9')
CEILING = D('0.01')


def pfd_du(rate_fit, coverage, renewal_years, proof_years=1):
    rate, ptc, renewal, proof = map(lambda x: D(str(x)), (rate_fit, coverage, renewal_years, proof_years))
    return rate * FIT * YEAR * (ptc * proof + (1 - ptc) * renewal) / 2


def base():
    # Table 4 published device terms; source conditions retained without rescaling.
    core_devices = sum(map(D, ['0.000300', '0.0000199', '0.000040', '0.00000218',
                              '0.000206', '0.000104', '0.00000280']))
    pilot = pfd_du(77, 0, 2)
    valve = pfd_du(433, '0.15', 2)
    core = core_devices + pilot + valve
    added = D('0.000300') + D('0.000204') + D('0.000370') + 3 * D('0.0000199') + 4 * D('0.000338')
    device_total = core + added
    residual = 6 * D('0.00025')
    shared = pfd_du(50, 0, 2)
    total = min(D(1), device_total + residual + shared + D('0.0005') + D('0.0001'))
    return {'pilot': pilot, 'valve': valve, 'core': core, 'device subtotal': device_total,
            'six assumed residual bounds': residual, 'assumed latent shared fault': shared,
            'assumed demand-linked dependency': D('0.0005'), 'assumed test/repair exposure': D('0.0001'),
            'conditional total': total, 'headroom': CEILING - total}


def sensitivity():
    # The source snapshot stores each scenario's recalculated core and added device terms.
    # Recompute the final union bound, not all underlying spreadsheet expressions.
    with (ROOT / 'data/reliability/sif_sensitivity.csv').open(encoding='utf-8', newline='') as f:
        for row in csv.reader(f):
            if len(row) < 10:
                continue
            try:
                core, extra, factor, latent, demand, exposure, recorded = map(D, row[1:8])
            except Exception:
                continue
            result = min(D(1), core + extra + factor * D('0.0015') + pfd_du(latent, 0, 2) + demand + exposure)
            if abs(result - recorded) > D('1e-12'):
                raise AssertionError(f'Sensitivity mismatch: {row[0]}')
            yield row[0], result


if __name__ == '__main__':
    terms = base()
    assert terms['conditional total'] == D('0.009681699')
    for key, value in terms.items():
        print(f'{key:36s} {value:.9f}')
    print('\nSensitivity (conditional model only):')
    for label, pfd in sensitivity():
        print(f'{label:34s} {pfd:.9f}  {"below ceiling" if pfd < CEILING else "fails target"}')
