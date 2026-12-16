#!/usr/bin/env python3
"""Mines my career into a real hash chain: writes chain.json and chain.svg.

Each block's hash is sha256(prev_hash + data + nonce), mined until it starts with DIFFICULTY zeros.
Add a block to BLOCKS (oldest first) and run `python3 mine.py` to extend the chain.
"""
import hashlib
import json
from html import escape

DIFFICULTY = 4
BLOCKS = [  # (company, role, years)
    ("Genesis", "DeFi Research & Dev", "2019–2021"),
    ("Colectomy", "Co-founder · Engineer", "2021–2022"),
    ("TeleportDAO", "Contracts & Research", ""),
    ("CEX Labs", "Blockchain Engineer", "2022–2025"),
    ("FunDeSci", "Tech Lead · Contracts", "2023–2025"),
    ("Inframarkets", "Full-Stack · Solana", ""),
    ("Soundness Labs", "Rust · ZKP Systems", ""),
    ("Stealth", "Founder · AI Agents", "now"),
]


def mine(prev, data):
    nonce = 0
    while True:
        digest = hashlib.sha256((prev + data + str(nonce)).encode()).hexdigest()
        if digest.startswith("0" * DIFFICULTY):
            return nonce, digest
        nonce += 1


def build_chain():
    chain, prev = [], "0" * 64
    for height, (company, role, years) in enumerate(BLOCKS):
        data = f"#{height} {company} | {role} | {years}"
        nonce, digest = mine(prev, data)
        chain.append({"height": height, "data": data, "nonce": nonce, "prev": prev, "hash": digest})
        prev = digest
    return chain


def short(h):
    return f"{h[:10]}…{h[-4:]}"


def svg(chain):
    w, card_w, card_h, gap, per_row = 820, 176, 118, 28, 4
    rows = (len(chain) + per_row - 1) // per_row
    h = 44 + rows * card_h + (rows - 1) * 46
    left = (w - per_row * card_w - (per_row - 1) * gap) // 2
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
        f'aria-label="My career as a hash chain of {len(chain)} blocks">',
        "<style>text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;fill:#c9d1d9}"
        ".n{fill:#7ee787;font-size:12px;font-weight:700}.c{fill:#f0f6fc;font-size:15px;font-weight:700}"
        ".r{font-size:11px;fill:#8b949e}.k{font-size:10.5px;fill:#6e7681}.hh{font-size:10.5px;fill:#d2a8ff}"
        ".b{animation:in .5s ease-out backwards}.ln{stroke-dasharray:1;animation:draw .5s backwards}"
        "@keyframes in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}"
        "@keyframes draw{from{stroke-dashoffset:1}}"
        "@media (prefers-reduced-motion:reduce){.b,.ln{animation:none}}</style>",
        f'<rect width="{w}" height="{h}" rx="12" fill="#0d1117" stroke="#30363d"/>',
    ]
    pos = []
    for i, _ in enumerate(chain):
        row, col = divmod(i, per_row)
        pos.append((left + col * (card_w + gap), 22 + row * (card_h + 46)))
    for i, block in enumerate(chain):
        x, y = pos[i]
        delay = i * 0.45
        if i:  # link from the previous block
            px, py = pos[i - 1]
            if py == y:
                d = f"M{px + card_w},{y + card_h / 2} H{x}"
            else:
                mid = py + card_h + 23
                d = f"M{px + card_w / 2},{py + card_h} V{mid} H{x + card_w / 2} V{y}"
            out.append(f'<path class="ln" pathLength="1" d="{d}" fill="none" stroke="#3fb950" stroke-width="2" '
                       f'marker-end="url(#a)" style="animation-delay:{delay - 0.2:.2f}s"/>')
        company, role, years = BLOCKS[i]
        head = " · head" if i == len(chain) - 1 else (" · genesis" if i == 0 else "")
        stroke = "#3fb950" if head == " · head" else "#30363d"
        out.append(f'<g class="b" style="animation-delay:{delay:.2f}s">'
                   f'<rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="8" fill="#161b22" stroke="{stroke}"/>'
                   f'<text x="{x + 12}" y="{y + 20}" class="n">BLOCK #{i}{escape(head)}</text>'
                   f'<text x="{x + 12}" y="{y + 42}" class="c">{escape(company)}</text>'
                   f'<text x="{x + 12}" y="{y + 59}" class="r">{escape(role)}</text>'
                   f'<text x="{x + 12}" y="{y + 74}" class="r">{escape(years)}</text>'
                   f'<text x="{x + 12}" y="{y + 93}" class="k">prev <tspan class="hh">{short(block["prev"])}</tspan></text>'
                   f'<text x="{x + 12}" y="{y + 108}" class="k">hash <tspan class="hh">{short(block["hash"])}</tspan></text>'
                   "</g>")
    out.insert(2, '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
                  'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#3fb950"/></marker></defs>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def verify(chain):
    prev = "0" * 64
    for b in chain:
        digest = hashlib.sha256((prev + b["data"] + str(b["nonce"])).encode()).hexdigest()
        assert b["prev"] == prev and digest == b["hash"] and digest.startswith("0" * DIFFICULTY), b["data"]
        prev = digest


if __name__ == "__main__":
    chain = build_chain()
    verify(chain)
    with open("chain.json", "w") as f:
        json.dump(chain, f, indent=2, ensure_ascii=False)
        f.write("\n")
    with open("chain.svg", "w") as f:
        f.write(svg(chain))
    print("head", chain[-1]["hash"])
