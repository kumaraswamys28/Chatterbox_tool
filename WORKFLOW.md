# Shared narration workflow

1. Read AGENTS.md and defaults.json. Resolve all paths relative to this checkout.
2. On a new PC run setup.ps1 following README.md. For an installed runtime run verify_setup.cmd.
3. Read the requested current script. Narrate only the supplied wording, excluding headings. Blank lines are paragraph boundaries; preserve them. Explain any necessary long-text regrouping before doing it, since chunking can affect the take.
4. Use generate.cmd script.txt --output previews/unique-name.wav. Default seed is 611, reset for every paragraph; original English model and bundled Viraj sample, unchanged sampling settings and default 0.42-second paragraph gap. No processing to force a target duration.
5. Run check_audio.cmd on that WAV. Exit 2 is a review flag. Report meaningful differences, show the real WAV immediately, and request listening review. ASR cannot confirm accent/emotion/pronunciation. Never silently try another seed or settings after a flag.
6. Replace approved audio only after the user's approval, then compare SHA-256 source/destination hashes. Preserve earlier takes.

Generation uses CUDA. CPU is only an explicitly agreed fallback. Downloads are needed for setup; normal generation uses local assets offline. Keep dependencies/models pinned. Do not use optional Indic LoRA for English recordings.

The script resets Python, NumPy and PyTorch RNGs each paragraph. Text, paragraph grouping, device and dependency versions can still affect output. This package includes no drone project paths or approved project audio library.
