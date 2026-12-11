param(
    [string]$UvPath = 'uv',
    [string]$FFmpegDirectory
)
$ErrorActionPreference = 'Stop'
$taskRoot = $PSScriptRoot
if ([Environment]::OSVersion.Platform -ne [PlatformID]::Win32NT -or -not [Environment]::Is64BitProcess) { throw 'Use 64-bit PowerShell on Windows.' }
$uvVersion = & $UvPath --version
if ($LASTEXITCODE -ne 0 -or $uvVersion -notmatch '^uv 0\.12\.23(?:\s|$)') { throw 'Install uv 0.12.23 or supply -UvPath. See README.md.' }
if (-not $FFmpegDirectory) {
    $ffmpegCommand = Get-Command ffmpeg.exe -ErrorAction SilentlyContinue
    if ($ffmpegCommand) { $FFmpegDirectory = Split-Path -Parent $ffmpegCommand.Source }
}
if (-not $FFmpegDirectory) { throw 'Supply -FFmpegDirectory containing ffmpeg.exe and ffprobe.exe.' }
foreach ($exe in @('ffmpeg.exe','ffprobe.exe')) {
    if (-not (Test-Path -LiteralPath (Join-Path $FFmpegDirectory $exe) -PathType Leaf)) { throw "Missing $exe in FFmpegDirectory." }
}
$env:UV_PYTHON_INSTALL_DIR = Join-Path $taskRoot 'python-managed'
$env:UV_CACHE_DIR = Join-Path $taskRoot 'cache/uv'
$env:PYTHONDONTWRITEBYTECODE = '1'
& $UvPath python install 3.11.17 --no-registry --no-bin
if ($LASTEXITCODE -ne 0) { throw 'Managed Python installation failed.' }
if (-not (Test-Path -LiteralPath (Join-Path $taskRoot '.venv/Scripts/python.exe'))) {
    & $UvPath venv (Join-Path $taskRoot '.venv') --python 3.11.17 --managed-python
    if ($LASTEXITCODE -ne 0) { throw 'Virtual environment creation failed.' }
}
$taskPython = Join-Path $taskRoot '.venv/Scripts/python.exe'
& $UvPath pip install --python $taskPython --no-deps --index-strategy unsafe-best-match --extra-index-url 'https://download.pytorch.org/whl/cu128' --requirement (Join-Path $taskRoot 'requirements-lock.txt')
if ($LASTEXITCODE -ne 0) { throw 'Pinned package installation failed; do not substitute versions silently.' }
$ffmpegTarget = Join-Path $taskRoot 'tools/ffmpeg'
New-Item -ItemType Directory -Path $ffmpegTarget -Force | Out-Null
$toolHashes = @{}
foreach ($exe in @('ffmpeg.exe','ffprobe.exe')) {
    $source = (Resolve-Path -LiteralPath (Join-Path $FFmpegDirectory $exe)).Path
    $target = Join-Path $ffmpegTarget $exe
    if ($source -ne $target) { Copy-Item -LiteralPath $source -Destination $target }
    $toolHashes["tools/ffmpeg/$exe"] = (Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
}
$toolHashes | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $taskRoot 'local-tools.sha256.json') -Encoding utf8
& $taskPython (Join-Path $taskRoot 'download_assets.py')
if ($LASTEXITCODE -ne 0) { throw 'Asset download/verification failed.' }
& (Join-Path $taskRoot 'verify_setup.cmd')
if ($LASTEXITCODE -ne 0) { throw 'Setup verification failed.' }
Write-Output 'Setup verified. Generate a new preview and review its audio before approving it.'
