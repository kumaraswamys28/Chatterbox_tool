"""Check a WAV and compare local Whisper transcription with its script."""
import argparse
from difflib import SequenceMatcher
import json
from pathlib import Path
import re
import wave
from runtime import ROOT, configure

def tokens(text):
    forms = {'centre':'center', 'centred':'centered', 'practise':'practice', 'practised':'practiced'}
    return [forms.get(w, w) for w in re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text.lower().replace('’', "'"))]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('audio', type=Path)
    parser.add_argument('--script', type=Path, help='Defaults to the preview .script.txt sidecar')
    args = parser.parse_args()
    script = args.script or args.audio.with_suffix('.script.txt')
    configure()
    import numpy as np
    import torch
    import whisper
    with wave.open(str(args.audio), 'rb') as audio:
        assert (audio.getnchannels(), audio.getsampwidth(), audio.getframerate()) == (1, 2, 24000), 'Expected mono PCM16 24kHz'
        signal = np.frombuffer(audio.readframes(audio.getnframes()), dtype='<i2').astype(float)
        duration = len(signal)/audio.getframerate()
    assert len(signal) and np.max(np.abs(signal)) > 100, 'Empty or silent audio'
    clipped = int(np.sum(np.abs(signal) >= 32767))
    torch.set_num_threads(4)
    model = whisper.load_model(str(ROOT / 'model/whisper-small.pt'), device='cpu')
    transcript = model.transcribe(str(args.audio), language='en', fp16=False, temperature=0)['text']
    expected, observed = tokens(script.read_text(encoding='utf-8-sig')), tokens(transcript)
    comparison = SequenceMatcher(None, expected, observed, autojunk=False)
    changes = [{'script':expected[a:b], 'heard':observed[c:d]}
               for op,a,b,c,d in comparison.get_opcodes() if op != 'equal']
    critical = {'left','right','up','down','arm','disarm','stop','motors'}
    flagged = clipped > 0 or comparison.ratio() < .97 or any(
        (set(change['script']) & critical) - (set(change['heard']) & critical) for change in changes)
    report = dict(audio=str(args.audio.resolve()), duration_seconds=duration,
        clipped_samples=clipped, transcript=transcript, text_similarity=comparison.ratio(),
        changes=changes, review_required=flagged,
        limitation='ASR and waveform checks do not verify accent, emotion, or natural delivery. User listening review is required.')
    args.audio.with_suffix('.qa.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(report, indent=2))
    return 2 if flagged else 0

if __name__ == '__main__':
    raise SystemExit(main())
