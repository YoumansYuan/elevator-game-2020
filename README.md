# Elevator Game

A small elevator puzzle game I made with Python + pygame in 2020.

**Play in the browser:** https://youmansyuan.github.io/elevator-game-2020/
(click the page once to start, then use the keyboard; desktop only)

**Download the desktop version:** [elevator-desktop.zip](https://youmansyuan.github.io/elevator-game-2020/elevator-desktop.zip)

## How to play

Take every passenger to the floor they want to go to, in as few steps as possible.

| Key | Action |
| --- | --- |
| ↑ / ↓ | Move the elevator up / down one floor |
| → | Let the passenger on this floor into the elevator |
| ← | Let a passenger out on this floor |
| R | Restart (when nobody is in the elevator) |
| Esc | Quit |

At most 2 people fit in the elevator.

## Run the desktop version

Requires Python 3 and pygame.

```
cd desktop/elevator
pip install -r requirements.txt
python main.py
```

## Repo layout

- `desktop/elevator/` — the original 2020 game, unchanged (plus `requirements.txt`).
- `web/` — browser build of the same game, packaged with [pygbag](https://pypi.org/project/pygbag/).
  `web/main.py` differs from the original only where the browser needs it:
  the unused `tkinter` import is removed, the main loop runs inside `async def main()` and yields once per frame,
  and the sounds are loaded as `.ogg` (converted from the original `.mp3`).
- `.github/workflows/pages.yml` — builds the web version and deploys it to GitHub Pages on every push to `main`.
