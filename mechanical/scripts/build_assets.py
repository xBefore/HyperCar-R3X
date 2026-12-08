"""Rebuild normalized reference models and measured battery envelope in millimeters."""
from pathlib import Path
import json
import sys
from build123d import import_step, export_step, Pos

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'mechanical' / 'components'))
from battery import battery_envelope

AUDIT = ROOT / 'docs' / 'local' / 'step_audit.json'
STANDARDIZED = ROOT / 'mechanical' / 'assets' / 'standardized'
GENERATED = ROOT / 'mechanical' / 'generated'

def main():
    STANDARDIZED.mkdir(parents=True, exist_ok=True)
    GENERATED.mkdir(parents=True, exist_ok=True)
    for name, entry in json.loads(AUDIT.read_text(encoding='utf-8')).items():
        print(f'Building {name}', flush=True)
        source = ROOT / entry['source']
        model = import_step(source)
        bounds = model.bounding_box()
        normalized = Pos(-bounds.min.X, -bounds.min.Y, -bounds.min.Z) * model
        destination = ROOT / entry['output']
        if not export_step(normalized, destination):
            raise RuntimeError(f'Failed to export {destination}')
    destination = GENERATED / 'battery_envelope.step'
    if not export_step(battery_envelope(), destination):
        raise RuntimeError(f'Failed to export {destination}')
    print('Asset generation complete', flush=True)

if __name__ == '__main__':
    main()
