# railbot-bots

Omarchy-style vector bot & model-logo packs for [RailBot](https://github.com/j5onrf/railbot).

## Default Pack (`botpack.json`)
![RailBot Classics](preview.svg)
```text
https://github.com/j5onrf/railbot-bots
```

## Model Logos (`packs/models.json`)
![Model Logos](packs/models-preview.svg)
```text
https://github.com/j5onrf/railbot-bots/blob/main/packs/models.json
```

## Schema (for AI-generated packs)
```json
{
  "name": "My Pack",
  "viewBox": "0 0 16 16",
  "bots": [
    { "id": "bot-1", "name": "Bot 1", "shell": "M...", "eyes": "M...", "crest": "" }
  ]
}
```
- `shell`: required SVG path `d` string (`[0-9a-zA-Z.,+-\s]`).
- `eyes`: optional (`""` for eye-less logos). Punches out the mask & powers blink/glow.
- `crest`: optional (`""`). Pulses on hover.
