"""Generate one review preview, keeping the approved voice settings fixed."""
import argparse
import hashlib
import json
from pathlib import Path
import random
import re
from runtime import ROOT, DEFAULTS, configure, load_model

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('script', type=Path, help='UTF-8 narration text; blank lines separate paragraphs')
    parser.add_argument('--output', type=Path, required=True, help='New preview WAV filename')
    parser.add_argument('--seed', type=int, default=DEFAULTS['seed'])
    parser.add_argument('--device', choices=['cuda', 'cpu'], default='cuda')
    args = parser.parse_args()
    if args.output.suffix.lower() != '.wav':
        parser.error('Output must be a .wav file.')
    outputs = [args.output, args.output.with_suffix('.json'), args.output.with_suffix('.script.txt')]
    if any(path.exists() for path in outputs):
        parser.error('Choose a new preview name; existing files are never overwritten.')
    text = args.script.read_text(encoding='utf-8-sig').strip()
    paragraphs = [p.strip() for p in re.split(r'\n\s*\n', text) if p.strip()]
    if not paragraphs:
        parser.error('The script is empty.')
    configure()
    import numpy as np
    import soundfile as sf
    import torch
    if args.device == 'cuda' and not torch.cuda.is_available():
        parser.error('CUDA is unavailable. Investigate first; CPU requires explicit --device cpu.')
    if args.device == 'cpu':
        torch.set_num_threads(8)
    model = load_model(args.device)
    reference = ROOT / 'reference/viraj-original.mp3'
    model.prepare_conditionals(str(reference), exaggeration=DEFAULTS['exaggeration'])
    pieces = []
    durations = []
    for index, paragraph in enumerate(paragraphs, 1):
        random.seed(args.seed)
        np.random.seed(args.seed)
        torch.manual_seed(args.seed)
        wav = model.generate(paragraph, language_id=DEFAULTS['language_id'],
            temperature=DEFAULTS['temperature'], exaggeration=DEFAULTS['exaggeration'],
            cfg_weight=DEFAULTS['cfg_weight'], repetition_penalty=DEFAULTS['repetition_penalty'],
            min_p=DEFAULTS['min_p'], top_p=DEFAULTS['top_p']).detach().cpu().numpy().reshape(-1)
        if not len(wav) or not np.isfinite(wav).all():
            raise RuntimeError(f'Invalid waveform in paragraph {index}; no final preview saved.')
        if pieces:
            pieces.append(np.zeros(round(DEFAULTS['paragraph_gap_seconds']*model.sr), dtype=np.float32))
        pieces.append(wav)
        durations.append(len(wav)/model.sr)
        print(f'Paragraph {index}/{len(paragraphs)} generated with seed {args.seed}.', flush=True)
    audio = np.concatenate(pieces)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    sf.write(args.output, audio, model.sr, subtype='PCM_16')
    outputs[2].write_text('\n\n'.join(paragraphs), encoding='utf-8')
    metadata = dict(DEFAULTS, seed=args.seed, device=args.device,
        model='ChatterboxMultilingualTTS', indic_lora_used=False,
        reference=str(reference), reference_sha256=hashlib.sha256(reference.read_bytes()).hexdigest(),
        paragraphs=paragraphs, paragraph_seconds=durations, duration_seconds=len(audio)/model.sr,
        sample_rate=model.sr, format='mono PCM16 WAV', speed_adjustment=None,
        status='preview_awaiting_user_review')
    outputs[1].write_text(json.dumps(metadata, indent=2), encoding='utf-8')
    print(f'PREVIEW: {args.output.resolve()} ({len(audio)/model.sr:.2f}s), seed {args.seed}.', flush=True)
    print('Run check_audio.cmd, then show the preview for user approval. No saved lesson was replaced.')

if __name__ == '__main__':
    main()
