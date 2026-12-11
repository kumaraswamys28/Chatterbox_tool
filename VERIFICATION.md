# Package checks — 11 December 2026

- Original generator, checker, runtime helper, command launchers, defaults and Viraj reference copied without edits from the working installation.
- The downloaded-asset manifest uses the original hashes for six Chatterbox files, Whisper small and tokenizer support data. The model revision is pinned.
- All 95 package versions in requirements-lock.txt match the working source environment.
- Python source syntax and PowerShell setup-script syntax checks passed. Setup command options were checked against uv 0.12.23 help.
- A separate smoke copy of this package ran the packaged generator on CUDA and then the packaged audio checker, reusing the existing installation's environment/models through local test-only junctions. These junctions are not in the shared repository.
- Result: 5.28-second mono PCM16 24 kHz WAV, seed 611, original reference, unchanged defaults, zero clipped samples. Automated QA correctly requested listening review: it transcribed `saved Viraj` as `save verage`, `and` as `in`, and the spelled-out seed as digits. No seed/settings changes or regeneration were used to hide the flag. This is execution evidence, not listening approval.
- A complete fresh dependency/model download and installation on a second computer has **not** been tested. Package availability, internet access, driver support and that computer's GPU remain setup checks for the recipient.
- No generated recordings, installed environments, model binaries, source-machine accounts or personal lesson transcripts are included in the Git package.
