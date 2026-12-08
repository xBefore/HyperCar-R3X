"""Verify the complete original-file manifest without changing any source files."""
from pathlib import Path
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / 'docs' / 'local' / 'original_manifest.json'

def main():
    entries = json.loads(MANIFEST.read_text(encoding='utf-8'))
    failed = []
    for entry in entries:
        path = ROOT / entry['path']
        if not path.is_file() or path.stat().st_size != entry['bytes']:
            failed.append(entry['path'])
            continue
        with path.open('rb') as stream:
            digest = hashlib.file_digest(stream, 'sha256').hexdigest()
        if digest != entry['sha256']:
            failed.append(entry['path'])
    print(f'Checked {len(entries)} original files; mismatches: {len(failed)}')
    for name in failed:
        print(name)
    return bool(failed)

if __name__ == '__main__':
    sys.exit(main())
