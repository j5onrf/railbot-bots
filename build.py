#!/usr/bin/env python3
"""Convert monochrome SVGs in svgs/ into RailBot packs, individual bots/*.json, and SVG previews."""
import html, json, pathlib, re, urllib.request, xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent
SVGS_DIR = ROOT / "svgs"
BOTS_DIR = ROOT / "bots"
PACKS_DIR = ROOT / "packs"
SVGS_DIR.mkdir(exist_ok=True)
BOTS_DIR.mkdir(exist_ok=True)
PACKS_DIR.mkdir(exist_ok=True)

LOBE_SLUGS = [
    ("qwen", "Qwen"), ("grok", "Grok"), ("claude", "Claude"), ("gemini", "Gemini"),
    ("openai", "OpenAI"), ("deepseek", "DeepSeek"), ("mistral", "Mistral"), ("meta", "Meta"),
    ("ollama", "Ollama"), ("kimi", "Kimi"), ("zhipu", "Zhipu"), ("nvidia", "NVIDIA"),
    ("cohere", "Cohere"), ("perplexity", "Perplexity"), ("huggingface", "HuggingFace"),
    ("minimax", "MiniMax"), ("internlm", "InternLM"), ("openrouter", "OpenRouter"),
    ("anthropic", "Anthropic"), ("xai", "xAI"), ("yi", "Yi"), ("moonshot", "Moonshot"),
    ("baichuan", "Baichuan"), ("stepfun", "StepFun"), ("ling", "Ling"), ("antgroup", "InclusionAI"), ("liquid", "Liquid"),
]

def fetch_lobe_svgs():
    ok, skip = [], []
    for slug, _ in LOBE_SLUGS:
        out = SVGS_DIR / f"{slug}.svg"
        if out.exists() and out.stat().st_size > 20:
            ok.append(slug)
            continue
        got = None
        for base in [
            f"https://unpkg.com/@lobehub/icons-static-svg@latest/icons/{slug}.svg",
            f"https://registry.npmmirror.com/@lobehub/icons-static-svg/latest/files/icons/{slug}.svg",
        ]:
            try:
                with urllib.request.urlopen(base, timeout=8) as r:
                    raw = r.read().decode("utf-8", "ignore")
                    if "<svg" in raw:
                        got = raw
                        break
            except Exception:
                pass
        if got:
            out.write_text(got, encoding="utf-8")
            ok.append(slug)
        else:
            skip.append(slug)
    print(f"Fetched/cached {len(ok)} model SVGs; skipped {len(skip)}: {skip}")

def shape_to_d(el):
    tag = el.tag.split("}")[-1]
    if el.attrib.get("fill") == "none" and not el.attrib.get("stroke"):
        return ""
    if tag == "path":
        return (el.attrib.get("d") or "").strip()
    if tag == "circle":
        cx = float(el.attrib.get("cx", 0))
        cy = float(el.attrib.get("cy", 0))
        r = float(el.attrib.get("r", 0))
        if r <= 0: return ""
        return f"M{cx-r:g} {cy:g}A{r:g} {r:g} 0 1 0 {cx+r:g} {cy:g}A{r:g} {r:g} 0 1 0 {cx-r:g} {cy:g}Z"
    if tag == "rect":
        x = float(el.attrib.get("x", 0)); y = float(el.attrib.get("y", 0))
        w = float(el.attrib.get("width", 0)); h = float(el.attrib.get("height", 0))
        if w <= 0 or h <= 0: return ""
        return f"M{x:g} {y:g}H{x+w:g}V{y+h:g}H{x:g}Z"
    if tag in ("polygon", "polyline"):
        pts = re.findall(r"-?\d+(?:\.\d+)?", el.attrib.get("points", ""))
        if len(pts) < 4: return ""
        pairs = [f"{pts[i]} {pts[i+1]}" for i in range(0, len(pts) - 1, 2)]
        return f"M{pairs[0]} L" + " L".join(pairs[1:]) + ("Z" if tag == "polygon" else "")
    return ""

def parse_svg_file(path):
    txt = path.read_text(encoding="utf-8", errors="ignore")
    root = ET.fromstring(txt)
    vb = (root.attrib.get("viewBox") or "0 0 24 24").strip()
    vb = re.sub(r"[^0-9 ]", " ", vb)
    vb = " ".join(vb.split()[:4]) or "0 0 24 24"
    parts = [d for el in root.iter() for d in [shape_to_d(el)] if d]
    shell = " ".join(parts)
    if not shell or len(shell) > 4096:
        return None
    if not re.fullmatch(r"[0-9a-zA-Z.,+\-\s]+", shell):
        return None
    return vb, shell

def make_preview_svg(title, bots, out_path, cols=6):
    if not bots:
        return
    cell_w, cell_h, pad = 112, 90, 20
    rows = (len(bots) + cols - 1) // cols
    W, H = cols * cell_w + pad * 2, rows * cell_h + pad * 2 + 28
    defs = [
        '<radialGradient id="plush" cx="34%" cy="26%" r="72%">'
        '<stop offset="0%" stop-color="#fff" stop-opacity="0.52"/>'
        '<stop offset="48%" stop-color="#fff" stop-opacity="0.06"/>'
        '<stop offset="100%" stop-color="#000" stop-opacity="0.34"/>'
        '</radialGradient>'
    ]
    items = [
        f'<rect width="{W}" height="{H}" rx="14" fill="#191919" stroke="#262626"/>',
        f'<text x="{pad}" y="28" fill="#d4d4d4" font-family="system-ui,sans-serif" font-size="13" font-weight="600">{html.escape(title)} ({len(bots)})</text>'
    ]
    for i, b in enumerate(bots):
        c, r = i % cols, i // cols
        x = pad + c * cell_w + cell_w / 2
        y = 42 + pad + r * cell_h
        vb = b.get("viewBox", "0 0 24 24")
        vx, vy, vw, vh = [int(z) for z in vb.split()]
        col = "#87a9ff" if i == 0 else "#a4b1cd"
        eyes = b.get("eyes", "")
        crest = b.get("crest", "")
        mid = f"m{i}"
        if eyes:
            defs.append(f'<mask id="{mid}"><rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="white"/><path d="{eyes}" fill="black"/></mask>')
        ma = f' mask="url(#{mid})"' if eyes else ""
        items.append(f'<rect x="{pad + c*cell_w + 5}" y="{y - 8}" width="{cell_w - 10}" height="{cell_h - 10}" rx="10" fill="#1f1f1f" stroke="#262626"/>')
        items.append(f'<svg x="{x - 18}" y="{y + 6}" width="36" height="36" viewBox="{vb}" fill="{col}">')
        if crest:
            items.append(f'<path d="{crest}"/>')
        items.append(f'<path d="{b["shell"]}"{ma}/><path d="{b["shell"]}" fill="url(#plush)"{ma}/>')
        items.append('</svg>')
        items.append(f'<text x="{x}" y="{y + 60}" text-anchor="middle" fill="#8c8c8c" font-family="monospace" font-size="11">{b["id"]}</text>')
    out_path.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{"".join(defs)}</defs>{"".join(items)}</svg>\n',
        encoding="utf-8"
    )

fetch_lobe_svgs()
names = dict(LOBE_SLUGS)
CHAT_MODEL_BOT = {
    "id": "chat-bubble",
    "name": "Chat",
    "viewBox": "0 0 24 24",
    "shell": "M5 4h14a3 3 0 0 1 3 3v8a3 3 0 0 1-3 3H9.2L4.5 21.5V18H5a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3Z",
    "eyes": "M6.6 11a1.4 1.4 0 1 0 2.8 0a1.4 1.4 0 1 0-2.8 0ZM10.6 11a1.4 1.4 0 1 0 2.8 0a1.4 1.4 0 1 0-2.8 0ZM14.6 11a1.4 1.4 0 1 0 2.8 0a1.4 1.4 0 1 0-2.8 0Z",
    "crest": ""
}
CHAT_ROUND_BOT = {
    "id": "chat-round",
    "name": "Chat Round",
    "viewBox": "0 0 24 24",
    "shell": "M12 3a9 9 0 0 1 9 9c0 4.2-2.9 7.7-6.8 8.7L12 23.5v-2.6A9 9 0 1 1 12 3Z",
    "eyes": "M8.2 11.5a1.4 1.4 0 1 0 2.8 0a1.4 1.4 0 1 0-2.8 0ZM13 11.5a1.4 1.4 0 1 0 2.8 0a1.4 1.4 0 1 0-2.8 0Z",
    "crest": ""
}
model_bots = [CHAT_MODEL_BOT, CHAT_ROUND_BOT]
(BOTS_DIR / "chat-bubble.json").write_text(json.dumps(CHAT_MODEL_BOT, indent=2) + "\n", encoding="utf-8")
(BOTS_DIR / "chat-round.json").write_text(json.dumps(CHAT_ROUND_BOT, indent=2) + "\n", encoding="utf-8")
for svg_file in sorted(SVGS_DIR.glob("*.svg")):
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", svg_file.stem).strip("-")
    if not slug: continue
    parsed = parse_svg_file(svg_file)
    if not parsed:
        print(f"Skipped complex/non-path SVG: {svg_file.name}")
        continue
    vb, shell = parsed
    entry = {"id": slug, "name": names.get(slug, slug), "viewBox": vb, "shell": shell, "eyes": "", "crest": ""}
    model_bots.append(entry)
    (BOTS_DIR / f"{slug}.json").write_text(json.dumps(entry, indent=2) + "\n", encoding="utf-8")

models_pack = {"name": "Model Logos", "viewBox": "0 0 24 24", "bots": model_bots}
(PACKS_DIR / "models.json").write_text(json.dumps(models_pack, indent=2) + "\n", encoding="utf-8")

classics = json.loads((ROOT / "botpack.json").read_text(encoding="utf-8"))
make_preview_svg(classics["name"], classics["bots"], ROOT / "preview.svg", cols=5)
make_preview_svg(models_pack["name"], models_pack["bots"], PACKS_DIR / "models-preview.svg", cols=6)
pixel_pack = json.loads((PACKS_DIR / "pixel.json").read_text(encoding="utf-8"))
make_preview_svg(pixel_pack["name"], pixel_pack["bots"], PACKS_DIR / "pixel-preview.svg", cols=6)
swarm_pack = json.loads((PACKS_DIR / "swarm.json").read_text(encoding="utf-8"))
make_preview_svg(swarm_pack["name"], swarm_pack["bots"], PACKS_DIR / "swarm-preview.svg", cols=5)
if (PACKS_DIR / "misc.json").is_file():
    misc_pack = json.loads((PACKS_DIR / "misc.json").read_text(encoding="utf-8"))
    make_preview_svg(misc_pack["name"], misc_pack["bots"], PACKS_DIR / "misc-preview.svg", cols=5)
if (PACKS_DIR / "grimdark.json").is_file():
    grim_pack = json.loads((PACKS_DIR / "grimdark.json").read_text(encoding="utf-8"))
    for b in grim_pack["bots"]:
        (BOTS_DIR / f"{b['id']}.json").write_text(json.dumps(b, indent=2) + "\n", encoding="utf-8")
    make_preview_svg(grim_pack["name"], grim_pack["bots"], PACKS_DIR / "grimdark-preview.svg", cols=4)
if (PACKS_DIR / "paladin.json").is_file():
    pal_pack = json.loads((PACKS_DIR / "paladin.json").read_text(encoding="utf-8"))
    for b in pal_pack["bots"]:
        (BOTS_DIR / f"{b['id']}.json").write_text(json.dumps(b, indent=2) + "\n", encoding="utf-8")
    make_preview_svg(pal_pack["name"], pal_pack["bots"], PACKS_DIR / "paladin-preview.svg", cols=4)
if (PACKS_DIR / "agents.json").is_file():
    agents_pack = json.loads((PACKS_DIR / "agents.json").read_text(encoding="utf-8"))
    for b in agents_pack["bots"]:
        (BOTS_DIR / f"{b['id']}.json").write_text(json.dumps(b, indent=2) + "\n", encoding="utf-8")
    make_preview_svg(agents_pack["name"], agents_pack["bots"], PACKS_DIR / "agents-preview.svg", cols=4)
if (PACKS_DIR / "starter.json").is_file():
    starter_pack = json.loads((PACKS_DIR / "starter.json").read_text(encoding="utf-8"))
    make_preview_svg(starter_pack["name"], starter_pack["bots"], PACKS_DIR / "starter-preview.svg", cols=5)
if (PACKS_DIR / "openbot.json").is_file():
    openbot_pack = json.loads((PACKS_DIR / "openbot.json").read_text(encoding="utf-8"))
    for b in openbot_pack["bots"]:
        (BOTS_DIR / f"{b['id']}.json").write_text(json.dumps(b, indent=2) + "\n", encoding="utf-8")
    make_preview_svg(openbot_pack["name"], openbot_pack["bots"], PACKS_DIR / "openbot-preview.svg", cols=5)
print(f"Built {len(model_bots)} model logos + individual bots/*.json + previews.")
