"""Fetch pinned public runtime assets, verify bytes, and extract tokenizer support."""
import hashlib
import json
from pathlib import Path
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parent

def digest(path):
    with path.open('rb') as source:
        return hashlib.file_digest(source, 'sha256').hexdigest()

def fetch_asset(asset):
    target = ROOT / asset['path']
    if target.is_file() and digest(target) == asset['sha256']:
        print(f"Verified existing {asset['path']}", flush=True)
        return
    if target.exists():
        raise RuntimeError(f'Existing asset has unexpected bytes: {target}; investigate before replacing it.')
    target.parent.mkdir(parents=True, exist_ok=True)
    partial = target.with_name(target.name + '.part')
    print(f"Downloading {asset['path']}", flush=True)
    request = urllib.request.Request(asset['url'], headers={'User-Agent': 'Viraj-Chatterbox-Setup/1'})
    with urllib.request.urlopen(request, timeout=120) as response, partial.open('wb') as output:
        while chunk := response.read(1024 * 1024):
            output.write(chunk)
    if digest(partial) != asset['sha256']:
        raise RuntimeError(f'Checksum mismatch: {partial}; no final asset installed.')
    partial.replace(target)

def main():
    manifest = json.loads((ROOT / 'download-manifest.json').read_text(encoding='utf-8'))
    for asset in manifest:
        fetch_asset(asset)
    tokenizer_root = (ROOT / 'cache/pkuseg/spacy_ontonotes').resolve()
    with zipfile.ZipFile(ROOT / 'cache/pkuseg/spacy_ontonotes.zip') as archive:
        for entry in archive.infolist():
            destination = (tokenizer_root / entry.filename).resolve()
            if not destination.is_relative_to(tokenizer_root):
                raise RuntimeError('Unsafe tokenizer archive path.')
        archive.extractall(tokenizer_root)
    print('All pinned assets verified.')

if __name__ == '__main__':
    main()
