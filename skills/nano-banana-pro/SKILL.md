---
name: nano-banana-pro
description: Generate images from a text prompt using Ollama (flux or other image model). Use when the user asks to create, draw, or generate an image.
when_to_use: User asks to generate an image, draw something, create a picture, or "nano banana pro" image. Run the script with the user's prompt.
---

# Nano Banana Pro (image generation)

1. **Get the prompt** from the user (what to draw/generate).
2. **Run:** `exec` with command: `python3 /root/.openclaw/workspace/skills/nano-banana-pro/scripts/generate_image.py "USER_PROMPT_HERE"` (replace with the actual prompt, properly quoted).
3. The script writes an image to `workspace/canvas/` or a path it returns. **Use the exact path returned** when sending media (read that path; do not use a literal like "full_path" or a line of text as the path).
4. If the script fails (e.g. image model not installed), tell the user: "Image generation failed. Install an Ollama image model: ollama pull x/flux2-klein" and suggest they try again after that.

When sending the generated image to WhatsApp, use the **actual file path** returned by the script (e.g. `/root/.openclaw/canvas/generated_YYYYMMDD_HHMMSS.png`), not a placeholder.
