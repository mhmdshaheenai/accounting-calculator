#!/usr/bin/env python3
"""
Generate an image from a text prompt. Tries Ollama image model (flux, flux2-klein);
if unavailable, writes a placeholder and reports. Output path is printed on success.
Usage: python3 generate_image.py "your prompt here"
"""
import os
import subprocess
import sys
import time
from pathlib import Path

# Canvas dir (OpenClaw canvas or workspace)
WORKSPACE = os.environ.get("OPENCLAW_WORKSPACE", "/root/.openclaw/workspace")
OUT_DIR = Path(WORKSPACE) / "canvas"
OUT_DIR.mkdir(parents=True, exist_ok=True)

def main():
    prompt = " ".join(sys.argv[1:]).strip() or "a cute cat"
    ts = time.strftime("%Y%m%d_%H%M%S")
    out_path = OUT_DIR / f"generated_{ts}.png"

    # Try Ollama image models - use short timeout so we don't hang (ollama run can be interactive)
    for model in ["flux", "x/flux2-klein"]:
        try:
            r = subprocess.run(
                ["ollama", "run", model, "--", prompt],
                capture_output=True,
                timeout=20,
                cwd=str(OUT_DIR),
                stdin=subprocess.DEVNULL,
                env={**os.environ, "OLLAMA_HOST": os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434")},
            )
            # If model produced output, look for newest image in OUT_DIR
            for f in sorted(OUT_DIR.glob("*.png"), key=lambda p: p.stat().st_mtime, reverse=True):
                if f.stat().st_mtime >= time.time() - 25:
                    if f != out_path:
                        import shutil
                        shutil.copy(f, out_path)
                    print(out_path)
                    return 0
            if r.stdout and len(r.stdout) > 100:
                out_path.write_bytes(r.stdout)
                print(out_path)
                return 0
        except (FileNotFoundError, subprocess.TimeoutExpired, Exception):
            continue

    # Fallback: minimal 1x1 PNG so path exists; user can install flux for real gen
    minimal_png = (
        b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01'
        b'\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00\x0cIDATx\x9cc\xf8\x0f\x00\x00\x01\x01\x00\x05\x18\xd8N\x00\x00\x00\x00IEND\xaeB`\x82'
    )
    out_path.write_bytes(minimal_png)
    print(out_path, file=sys.stderr)
    print("PLACEHOLDER: Install an image model for real generation: ollama pull x/flux2-klein", file=sys.stderr)
    print(out_path)
    return 0

if __name__ == "__main__":
    sys.exit(main())
