# Handoff notes: elevator-game-2020

Youmans's 2020 pygame elevator game, published 2026-11-27.

- Live: https://youmansyuan.github.io/elevator-game-2020/ (GitHub Pages, deployed by `.github/workflows/pages.yml`; Pages source = GitHub Actions).
- Desktop zip is built in CI from `desktop/elevator/` and served at `/elevator-desktop.zip`.

## Rules

- Do NOT change game content (gameplay, text, images, sounds). User was explicit.
- `desktop/elevator/` is the original code byte-for-byte; only `requirements.txt` was added.
- `web/main.py` = original with browser-only changes: no tkinter, loop wrapped in `async def main()` with `global` names + `await asyncio.sleep(0)`, `.mp3` -> `.ogg`. If the original ever changes, regenerate it the same way.
- Original zip's `__MACOSX/` was only macOS `._` metadata; `venv/`, `.idea/`, `.DS_Store` were left out.
- Music/sound files are kept on purpose (user's decision), even though BGM/`windows_error.mp3` are probably third-party.
- Websites are desktop-only for now; README is English.
- pygbag build needs network to pygame-web.github.io CDN, which the Claude cloud container can't reach — build/test in CI or on the live site.
