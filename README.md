# The Butterfly Effect

A local-first text RPG. Start with any premise, then play through an original procedural narrative shaped by your actions, character, world state, and consequences.

The story engine runs locally without an LLM. The game also resolves scene art through Pollinations and image search services, with bundled preset images as a fallback. Image requests can include the current scene prompt and its role, genre, and location; use offline image blocking or disable image retrieval if you do not want those details sent to third parties. There are no accounts or audio layers.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

Open http://127.0.0.1:5050. Set `PORT=5000` only if that port is free on your machine.

## How it works

- Enter an opening premise, such as “A disgraced cartographer searches for the road that betrayed her.”
- The narrative engine derives a genre, identity, motive, location, regional tensions, character sheet, threads, and possible consequences.
- Choose a suggested action or write your own. Each turn changes the persistent world state.
- Save private checkpoints and fork from any one to explore a different outcome.

## Privacy and saves

Saves are JSON files in `saves/`. Every new story gets a high-entropy private access key, passed in the game URL and stored only as a hash in the save file. The server does not expose a global save or checkpoint listing, and a save cannot be read or changed without its key. Anyone with the full game URL can access that save, so treat it like a password.

For a Vercel deployment, saves use `/tmp` and are temporary: they can disappear between serverless instances or restarts. Use a persistent volume or replace the file store in `app.py` with a database before relying on deployed saves.

## Architecture

```
templates/index.html  →  POST /api/game/new
                              ↓
story_engine.py       →  narrative state + prose + choices
                              ↓
app.py                →  private save + exact checkpoint snapshot
                              ↓
templates/game.html   →  journal UI + player actions
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

The suite covers engine continuity and grounding, capability-key authorization, action flow, and checkpoint fork restoration.

## Configuration

Copy `.env.example` if you want to set a stable `SECRET_KEY`. `BUTTERFLY_SAVES_DIR` may point to another local persistent directory.

## License

MIT
