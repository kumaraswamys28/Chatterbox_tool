"""Paths for this self-contained Windows Chatterbox installation."""
import json
import os
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent
DEFAULTS = json.loads((ROOT / 'defaults.json').read_text(encoding='utf-8'))

def configure():
    os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    os.environ['HF_HUB_OFFLINE'] = '1'
    os.environ['HF_HOME'] = str(ROOT / 'cache/huggingface')
    os.environ['PKUSEG_HOME'] = str(ROOT / 'cache/pkuseg')
    os.environ['NUMBA_CACHE_DIR'] = str(ROOT / 'cache/numba')
    os.environ['NUMBA_CACHE_LOCATOR_CLASSES'] = 'UserProvidedCacheLocator'
    os.environ['PATH'] = str(ROOT / 'tools/ffmpeg') + os.pathsep + os.environ.get('PATH', '')
    (ROOT / 'cache/numba').mkdir(parents=True, exist_ok=True)

def load_model(device):
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    with patch('chatterbox.models.tokenizers.tokenizer.hf_hub_download',
               side_effect=lambda **file: ROOT / 'model' / file['filename']):
        return ChatterboxMultilingualTTS.from_local(ROOT / 'model', device=device)
