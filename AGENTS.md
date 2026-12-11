# Shared Viraj Chatterbox audio tool

Read WORKFLOW.md and defaults.json before generating. Treat this folder as the tool root; never assume a particular username, Desktop location or drone project exists.

Use the original ChatterboxMultilingualTTS model (chatterbox-tts 0.1.7), English, and reference/viraj-original.mp3. The default seed is **611**, reset before every paragraph using Python, NumPy and PyTorch RNGs. Preserve every other defaults.json setting. Use generate.cmd so settings are applied by code.

Do not silently change the seed, model, reference, parameters, device, chunking or pacing after a QA flag. Explain an experimental change and obtain agreement first. Do not add tempo, pitch, volume or emotion postprocessing. Do not use an Indic adapter for these English recordings.

Run verify_setup.cmd first. Generate uniquely named previews, run check_audio.cmd, and share each real WAV immediately after its check. Report meaningful transcript differences. QA exit code 2 means listening review is needed, not permission to change settings. Never claim to have listened when only automated checks ran.

Wait for approval before replacing approved audio; after an authorized copy, compare SHA-256 hashes. Do not overwrite existing previews. Read the user's latest supplied script, preserve wording and paragraph boundaries, and omit headings from narration. If long text requires different chunking, explain it first.

Use setup.ps1 for a fresh installation. Keep model files, caches, environments, generated audio and credentials out of Git. Do not upgrade pinned dependencies or edit fixed defaults as routine maintenance. CPU fallback needs explicit agreement. Do not delete this tool folder during experiment cleanup.
