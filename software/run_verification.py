"""Run the reproducible WP05 verification suite and capture unedited output."""
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / 'evidence'


def main():
    EVIDENCE.mkdir(exist_ok=True)
    meta = {'execution_utc': datetime.now(timezone.utc).isoformat(),
            'python': sys.version, 'platform': platform.platform(), 'commands': []}
    commands = [
        (['-m', 'coverage', '--version'], 'coverage_version.txt'),
        (['-m', 'coverage', 'erase'], 'coverage_erase.txt'),
        (['-m', 'coverage', 'run', '--branch', '--source=controller,plant', '-m', 'unittest', 'discover', '-s', 'tests', '-v'], 'test_output.txt'),
        (['-m', 'coverage', 'report', '-m'], 'coverage.txt'),
        (['-m', 'coverage', 'json', '-o', 'evidence/coverage.json'], 'coverage_json_output.txt'),
        (['demo.py'], 'demo_output.txt'),
    ]
    for args, file in commands:
        proc = subprocess.run([sys.executable, *args], cwd=ROOT, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace')
        (EVIDENCE / file).write_text(proc.stdout, encoding='utf-8')
        meta['commands'].append({'argv': [sys.executable, *args], 'exit_code': proc.returncode, 'output': file})
        print(f'{file}: exit={proc.returncode}')
    meta['finished_utc'] = datetime.now(timezone.utc).isoformat()
    (EVIDENCE / 'run_metadata.json').write_text(json.dumps(meta, indent=2)+'\n', encoding='utf-8')
    return int(any(c['exit_code'] != 0 for c in meta['commands']))


if __name__ == '__main__':
    raise SystemExit(main())
