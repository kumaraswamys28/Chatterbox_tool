# Viraj Chatterbox — shared English narration workflow

This is a shareable Windows source package for the existing Viraj narration tool. It includes the actual voice reference, original generator/checker, fixed defaults and instructions for AI assistants. Model weights and Python dependencies download during setup instead of being committed to Git.

## Set up on another Windows PC

Requirements: Windows x64, a CUDA-capable NVIDIA GPU with a suitable installed driver, internet for initial setup, and enough disk space for several GB of models plus Python/PyTorch. The original working machine has an RTX 5070 Laptop GPU with 8 GB VRAM. Other hardware has not been validated by this package.

1. Clone or download this repository.
2. Install **uv 0.12.23** from [Astral's release](https://github.com/astral-sh/uv/releases/tag/0.12.23). Place `uv.exe` on PATH or pass its path below. See [uv installation documentation](https://docs.astral.sh/uv/getting-started/installation/).
3. Install a Windows FFmpeg build containing both `ffmpeg.exe` and `ffprobe.exe`, for example from [Gyan](https://www.gyan.dev/ffmpeg/builds/). Keep the build's license/source information. Setup copies these executables locally; FFmpeg is not redistributed in this Git repository.
4. In PowerShell, from this repository, run:

```powershell
.\setup.ps1 -FFmpegDirectory 'C:\ffmpeg\bin'
# If uv is not on PATH:
# .\setup.ps1 -UvPath 'C:\tools\uv.exe' -FFmpegDirectory 'C:\ffmpeg\bin'
```

Setup installs managed Python 3.11.17 under this folder, creates `.venv`, installs the exact recorded package versions including PyTorch 2.8.0+cu128, downloads pinned Chatterbox/Whisper/tokenizer assets, verifies their SHA-256 hashes, and runs the setup check. It stops on errors; it does not substitute another model, seed or CPU fallback. Dependencies are installed with `--no-deps` because the original package's metadata conflicts with the tested CUDA package versions; all recorded packages are listed explicitly.

If PowerShell policy blocks the script, review it and use your organization's approved script-running method. Network restrictions and hardware requirements still apply. Do not move an installed `.venv`; clone into the desired final folder and run setup there.

## Generate and review

Create a UTF-8 `script.txt`. Blank lines separate paragraphs. Then run:

```powershell
.\verify_setup.cmd
.\generate.cmd .\script.txt --output .\previews\my-clip-take001.wav
.\check_audio.cmd .\previews\my-clip-take001.wav
```

The output is mono PCM16 WAV at 24 kHz, accompanied by exact-script and generation metadata sidecars. Checking creates a `.qa.json`. Checker exit code 2 means review is required. Listen before approving; speech recognition does not establish pronunciation, emotion or natural timing. No saved approved lesson file is replaced automatically.

## Give this to your AI assistant

Open this repository as the local project in Codex or an assistant with authorized filesystem and command access. Codex discovers `AGENTS.md` guidance in its project/working-directory chain ([documentation](https://learn.chatgpt.com/docs/agent-configuration/agents-md)). An ordinary chat must have tools/access to this computer to execute these commands; attaching instructions alone is not an installation.

Paste this starter message, replacing the path:

> Use the Chatterbox tool at `<my local folder>`. First read AGENTS.md, WORKFLOW.md and defaults.json. Keep the original English model, bundled Viraj reference and seed 611 reset per paragraph, with all saved settings unchanged. Run verify_setup.cmd. For each script, generate a new preview with generate.cmd, run check_audio.cmd, report meaningful flagged differences, and show me the WAV for review. Ask before changing seeds, settings, pacing or the reference, and before replacing approved audio.

## Fixed settings

| Setting | Value |
| --- | --- |
| Voice | Bundled `reference/viraj-original.mp3` (original bytes) |
| Model | Original `ChatterboxMultilingualTTS`, chatterbox-tts 0.1.7 |
| Model revision | `5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18` |
| Language / seed | English / **611 reset per paragraph** |
| Temperature / exaggeration / CFG | 0.60 / 0.25 / 0.50 |
| Repetition penalty / min-p / top-p | 2.0 / 0.05 / 1.0 |
| Paragraph gap | 0.42 seconds |
| Pacing | Natural; no speed, pitch or volume processing |

The generator reads defaults.json directly. Verification checks the original defaults and reference hashes. The explicit `--seed` option remains available only for user-approved variations. Identical seeds/settings do not guarantee byte-identical audio across different GPUs, libraries, text or paragraph grouping.

## Sharing and provenance

Push this small source repository. Do not commit `.venv`, models, FFmpeg, caches, previews, personal scripts or accounts/tokens. See `THIRD_PARTY.md`. The supplied voice reference is included at the owner's explicit request for sharing; this repository does not invent a separate public license or ownership claim for that recording or the local wrapper scripts. Confirm appropriate terms before broader redistribution.

This package was checked against the source installation, including an actual GPU generation and automated audio check using the packaged generator. A fresh network installation on another PC has not been tested. Read the verification report for the precise scope.
