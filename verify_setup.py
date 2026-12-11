"""Check fixed voice/settings, pinned packages, downloaded assets and local CUDA runtime."""
import hashlib
import importlib.metadata
import json
from pathlib import Path
import subprocess
import sys
from runtime import ROOT, DEFAULTS, configure

def digest(path):
    with path.open('rb') as source:
        return hashlib.file_digest(source, 'sha256').hexdigest()

def main():
    configure()
    manifest = json.loads((ROOT / 'assets.sha256.json').read_text(encoding='utf-8'))
    manifest.update(json.loads((ROOT / 'local-tools.sha256.json').read_text(encoding='utf-8-sig')))
    for name, expected in manifest.items():
        if digest(ROOT / name) != expected:
            raise RuntimeError(f'Checksum mismatch: {name}')
    for line in (ROOT / 'requirements-lock.txt').read_text(encoding='utf-8-sig').splitlines():
        if line.strip() and not line.startswith('#'):
            name, version = line.split('==', 1)
            if importlib.metadata.version(name) != version:
                raise RuntimeError(f'Pinned package differs: {name}; expected {version}')
    if sys.version_info[:3] != (3, 11, 17):
        raise RuntimeError('Expected Python 3.11.17')
    import torch
    import torchaudio
    import chatterbox
    import whisper
    for module in (torch, torchaudio, chatterbox, whisper):
        if not Path(module.__file__).resolve().is_relative_to(ROOT):
            raise RuntimeError(f'Package outside this tool folder: {module.__file__}')
    if not Path(sys.base_prefix).resolve().is_relative_to(ROOT):
        raise RuntimeError('Python runtime is outside this tool folder; run setup.ps1 here.')
    if not torch.cuda.is_available():
        raise RuntimeError('CUDA unavailable; CPU fallback needs explicit agreement.')
    for exe in ('ffmpeg.exe','ffprobe.exe'):
        subprocess.run([str(ROOT / 'tools/ffmpeg' / exe), '-version'], check=True, stdout=subprocess.DEVNULL)
    print(f'Verified {len(manifest)} assets/settings and all pinned package versions.')
    print(f'English, seed {DEFAULTS["seed"]} per paragraph, original Viraj reference; {torch.cuda.get_device_name(0)}')

if __name__ == '__main__':
    main()
