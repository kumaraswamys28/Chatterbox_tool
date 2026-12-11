# Upstream components and reference provenance

- Chatterbox: Resemble AI, chatterbox-tts 0.1.7; original model from https://huggingface.co/ResembleAI/chatterbox at revision `5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18`. The installed package's MIT license is preserved in `licenses/chatterbox-MIT.txt`. Upstream package code and model weights are downloaded during setup, not included in this Git repository.
- Whisper: https://github.com/openai/whisper, installed version 20250625; small multilingual checkpoint is downloaded from OpenAI's URL and checked against the original SHA-256.
- Tokenizer support: https://github.com/explosion/spacy-pkuseg, spacy_ontonotes release v0.0.26; downloaded and checked against the hash recorded in the installed package.
- PyTorch/torchaudio: 2.8.0+cu128 from https://download.pytorch.org/whl/cu128. All other installed Python package versions are recorded in requirements-lock.txt; their upstream licenses continue to apply.
- Managed Python and uv: https://docs.astral.sh/uv/; setup uses uv 0.12.23 and Python 3.11.17. Neither is included in the Git commit.
- FFmpeg: not redistributed here. Supply your own Windows build with its corresponding license/source information. Setup records hashes of the executables copied locally.
- `reference/viraj-original.mp3`: the owner's provided original Viraj sample, SHA-256 `a4c37669fc3e1cb1e6d603f8120759eb15fd09eb8e2c91a4487daa387af30874`. The bytes are WAV data despite the historical .mp3 filename. It is included at the owner's explicit request. No separate public license for the reference recording was supplied; this notice does not claim one.

The local wrapper scripts and workflow are shared at the owner's request; no new blanket license was added on their behalf. This notice is provenance, not a replacement for upstream license texts or permission from a voice owner.
