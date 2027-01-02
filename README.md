# railbot-bots

Vector bots, pixel bots, and AI model logos for [RailBot](https://github.com/j5onrf/railbot).

## Easy 1-URL Install
Click the topbar bot/chevron icon in RailBot and paste any pack or single-bot URL:
- **Default Robots (`botpack.json`):** `https://github.com/j5onrf/railbot-bots`
- **Starter Pack (`packs/starter.json`):** `https://github.com/j5onrf/railbot-bots/blob/main/packs/starter.json`
- **Pixel Bots (`packs/pixel.json`):** `https://github.com/j5onrf/railbot-bots/blob/main/packs/pixel.json`
- **Model Logos (`packs/models.json`):** `https://github.com/j5onrf/railbot-bots/blob/main/packs/models.json`
- **Swarm Icons (`packs/swarm.json`):** `https://github.com/j5onrf/railbot-bots/blob/main/packs/swarm.json`
- **Misc & System (`packs/misc.json`):** `https://github.com/j5onrf/railbot-bots/blob/main/packs/misc.json`
- **Grimdark Pack (`packs/grimdark.json`):** `https://github.com/j5onrf/railbot-bots/blob/main/packs/grimdark.json`
- **Paladin Pack (`packs/paladin.json`):** `https://github.com/j5onrf/railbot-bots/blob/main/packs/paladin.json`
- **Agent Harnesses (`packs/agents.json`):** `https://github.com/j5onrf/railbot-bots/blob/main/packs/agents.json`
- **OpenBot Avatars (`packs/openbot.json`):** `https://github.com/j5onrf/railbot-bots/blob/main/packs/openbot.json`
- **Papercraft Bots (`packs/paper.json`):** `https://github.com/j5onrf/railbot-bots/blob/main/packs/paper.json`
- **Single Bot / Logo:** `https://github.com/j5onrf/railbot-bots/blob/main/bots/qwen.json` *(adds & assigns straight to the active project)*

Adding a new URL **merges** into your bot library so you can mix robots, pixel bots, and model logos across projects.

## Starter Pack (`packs/starter.json`)
![Starter Pack](packs/starter-preview.svg?v=1)

## RailBot Classics (`botpack.json`)
![RailBot Classics](preview.svg?v=2)

## Pixel Bots (`packs/pixel.json`)
![Pixel Bots](packs/pixel-preview.svg?v=2)

## Swarm Icons (`packs/swarm.json`)
![Swarm Icons](packs/swarm-preview.svg?v=1)

## Misc & System (`packs/misc.json`)
![Misc & System](packs/misc-preview.svg?v=5)

## Grimdark Pack (`packs/grimdark.json`)
![Grimdark Pack](packs/grimdark-preview.svg?v=1)

## Paladin Pack (`packs/paladin.json`)
![Paladin Pack](packs/paladin-preview.svg?v=1)

## Agent Harnesses (`packs/agents.json`)
![Agent Harnesses](packs/agents-preview.svg?v=1)

## OpenBot Avatars (`packs/openbot.json`)
![OpenBot Avatars](packs/openbot-preview.svg?v=1)

## Papercraft Bots (`packs/paper.json`)
![Papercraft Bots](packs/paper-preview.svg?v=3)

## Model Logos (`packs/models.json`)
![Model Logos](packs/models-preview.svg?v=4)

## Adding Your Own SVGs
Drop any monochrome `.svg` (e.g. `inkling2.svg`) into `svgs/` and run:
```bash
python3 build.py
```
This automatically generates `bots/<name>.json`, updates `packs/models.json`, and refreshes the SVG previews.

*Model brand logos in `packs/models.json` are sourced from [@lobehub/icons-static-svg](https://github.com/lobehub/lobe-icons) (MIT); trademarks belong to their respective owners.*

*OpenBot avatars in `packs/openbot.json` are sourced from [DominikScholz/open-bot-avatar](https://github.com/DominikScholz/open-bot-avatar).*
