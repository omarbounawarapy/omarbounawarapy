#!/usr/bin/env python3
"""Draw the cards of the README with headless Chrome: assets/projects/cards/NAME.png (wide) and NAME-phone.png.

Usage: python3 scripts/make_cards.py            all cards
       python3 scripts/make_cards.py music ...  only these
Every card has the same frame: logo, name, tag and one line at the top, where it leads at the bottom. Only the middle
looks like the project. Words, tags and links are in scripts/cards/text.json; the blocks between <!-- card NAME --> and
<!-- /card --> in README.md, and the text version of the cards, are rewritten from it. An image can hold one link, so a card with more links is cut: its
bottom row becomes NAME-link-1.png, NAME-link-2.png and so on.
CrawlViz, Wasel and Gsongfetch are built from scripts/cards/*.tsx, which import the real UI code of the repos next to
this one (the node_modules of gsongfetch/web and wasel/web must be installed). The others are drawn here; their numbers
are typed in below. merged, gta and music have several states and come out as animated WebP. Jason and the Bateman clip
in scripts/cards/clips/ are made from two Tenor GIFs.
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECTS = ROOT.parent
SRC = ROOT / 'scripts/cards'
OUT = ROOT / 'assets/projects/cards'
REAL_UI = ('crawlviz', 'wasel', 'gsongfetch')
CLIPS = {'music': 'bateman.mp4'}
ANIMATED = ('gta', 'music', 'merged')
WIDTHS = {'': 880, '-phone': 440}
FOOT = 66
TEXT = json.loads((SRC / 'text.json').read_text())

CSS = """
*{box-sizing:border-box;margin:0}body{background:transparent;font:17px/1.5 'Liberation Sans',Arial,sans-serif}
.card{position:relative}ul,ol{padding:0;list-style:none}
.gif{background:#f0f}
"""


def e(s):
    return html.escape(s, quote=False)


FRAME = """<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&display=block"><style>
body{margin:0;background:transparent}.fr{border:1px solid #3d444d;border-radius:14px;overflow:hidden;background:#1b222c}
.fr-head,.fr-foot{font-family:Geist,sans-serif;color:#f0f3f6;box-sizing:border-box;line-height:1.4}
.fr-head{display:grid;grid-template-columns:52px 1fr auto;column-gap:16px;align-items:center;padding:18px 22px}
.fr-logo{width:52px;height:52px;border-radius:12px;background:#f0f3f6;color:#1b222c;display:grid;place-items:center;overflow:hidden}.fr-logo img{width:52px;height:52px;display:block}.fr-logo svg{width:28px;height:28px}
.fr-name{font-size:25px;font-weight:700;letter-spacing:-.02em;line-height:1.2}.fr-tag{font-size:15px;color:#b6c0cb;text-align:right}.fr-lead{grid-column:2/-1;font-size:17px;color:#d5dbe2;text-wrap:pretty}
.fr-foot{height:FOOTpx;border-top:1px solid #3d444d;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;align-items:center}
.fr-link{display:flex;align-items:center;gap:14px;padding:0 22px;min-width:0}.fr-btn{display:inline-flex;align-items:center;gap:8px;background:#f0f3f6;color:#1b222c;border-radius:8px;padding:8px 14px;font-size:16px;font-weight:600;white-space:nowrap}.fr-btn svg{width:18px;height:18px;flex:none}
.fr-where{font-size:15px;color:#b6c0cb;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.fr-none{display:flex;align-items:center;gap:10px;padding:0 22px;font-size:15px;color:#b6c0cb}.fr-none svg{width:18px;height:18px}
.fr-many .fr-link{padding:0 6px;justify-content:center}.fr-many .fr-btn{font-size:14.5px;gap:6px;padding:8px 11px}.fr-short{display:none}
@media(max-width:600px){.fr-head{padding:16px;column-gap:14px}.fr-name{font-size:22px}.fr-lead{grid-column:1/-1;margin-top:10px;font-size:16.5px}.fr-tag{max-width:110px;font-size:14px;line-height:1.25}.fr-link{padding:0 16px;gap:10px}.fr-none{padding:0 16px}.fr-long{display:none}.fr-short{display:inline}
.fr-two .fr-link{padding:0 8px;justify-content:center}.fr-two .fr-where,.fr-two svg,.fr-many svg{display:none}.fr-many .fr-link{padding:0 3px}.fr-many .fr-btn{flex-direction:column;gap:0;padding:5px 2px;width:100%;justify-content:center;font-size:13.5px;line-height:1.3}}
</style>""".replace('FOOTpx', f'{FOOT}px')


def where(s):
    """On a phone there is no room for the address of a repo."""
    return f'<span class="fr-long">{e(s)}</span><span class="fr-short">on GitHub</span>' if s.startswith('github.com/') else e(s)


def svg(name):
    return (SRC / f'icons/{name}.svg').read_text()


def framed(name, body):
    """The part that is the same on every card."""
    t, many = TEXT[name], len(TEXT[name]['links'])
    logo = f'<img src="{(ROOT / "assets/projects" / t["icon"]).as_uri()}">' if t['icon'].endswith('.png') else svg(t['icon'])
    if many > 2:
        links = ''.join(f'<div class="fr-link"><span class="fr-btn"><span>{e(x["label"])}</span><span>{e(x["where"])}</span>{svg(x["icon"])}</span></div>' for x in t['links'])
    else:
        links = ''.join(f'<div class="fr-link"><span class="fr-btn">{e(x["label"])}{svg(x["icon"])}</span><span class="fr-where">{where(x["where"])}</span></div>' for x in t['links'])
    return (f'{FRAME}<div class="fr"><div class="fr-head"><div class="fr-logo">{logo}</div><div class="fr-name">{e(t["title"])}</div><div class="fr-tag">{e(t["tag"])}</div>'
            f'<div class="fr-lead">{e(t["lead"])}</div></div>{body}<div class="fr-foot {"fr-many" if many > 2 else "fr-two" if many == 2 else ""}">{links or f"""<div class="fr-none">{svg("lock")}No public repo for this one</div>"""}</div></div>')


def each(name, tag='li'):
    return ''.join(f'<{tag}>{e(p)}</{tag}>' for p in TEXT[name]['points'])


# ---- terminal windows -------------------------------------------------------------------------------------------------
TERM = """
.card{background:#1a1b26;color:#c0caf5;font:17px/1.55 'JetBrains Mono',monospace}
.bar{display:flex;align-items:center;gap:8px;background:#16161e;padding:10px 16px;color:#7982a9;font-size:14px}
.bar i{width:12px;height:12px;border-radius:50%;background:#f7768e}.bar i+i{background:#e0af68}.bar i+i+i{background:#9ece6a}.bar span{flex:1;text-align:center;margin-right:52px}
.body{padding:18px 22px 20px;white-space:pre-wrap;overflow-wrap:break-word}
.u{color:#9ece6a;font-weight:700}.p{color:#7aa2f7;font-weight:700}.dim{color:#7982a9}.y{color:#e0af68;font-weight:700}.r{color:#f7768e;font-weight:700}.g{color:#9ece6a}.c{color:#7dcfff}.h{font-weight:700;color:#fff}
.li{display:block;padding-left:1.3em;text-indent:-1.3em}.li::before{content:'• ';color:#bb9af7}
.kv{display:flex;justify-content:space-between;max-width:560px}.cur{background:#c0caf5}
"""


def terminal(title, *parts):
    return TERM, f'<div class="bar"><i></i><i></i><i></i><span>omar@arch: {title}</span></div><div class="body">' + ''.join(parts) + '</div>'


def cmd(line, where='~'):
    return f'<div><span class="u">omar@arch</span>:<span class="p">{where}</span>$ {e(line)}</div>'


def out(s):
    return f'<div>{s}</div>'


def notes(name, where, file='README'):
    """The card's words, as a file printed in the terminal."""
    return cmd(f'cat {file}', where) + ''.join(f'<span class="li">{e(p)}</span>' for p in TEXT[name]['points'])


def invoice():
    kv = lambda a, b, c='': f'<div class="kv {c}"><span>{a}</span><span>{b}</span></div>'
    w = '~/invoices'
    return terminal(w, cmd('invoice-tool extract INV-2026-0002.pdf', w),
                    kv('Invoice INV-2026-0002', 'TOTAL ERROR', 'r'), kv('Printed total', '188,813.24 EUR'),
                    kv('Actual total', '183,313.83 EUR'), kv('Difference', '+5,499.41 EUR', 'y'), notes('invoice', w))


def songfetch():
    w = '~/music'
    return terminal(w, cmd('pip install songfetch', w), out('<span class="g">Successfully installed songfetch-1.0.2</span>'),
                    cmd('cat albums.txt', w), out('Portishead<span class="dim">|</span>Dummy\nBurial<span class="dim">|</span>Untrue\nMassive Attack<span class="dim">|</span>Mezzanine'),
                    cmd('songfetch wishlist albums.txt --go', w), out('<span class="y">34 songs from 3 albums, about 154 MB</span>'), notes('songfetch', w))


def qwen():
    t, w = TEXT['qwen'], '~/qwen-coder-serve'
    css, body = terminal(w, cmd('claude', w),
        f'<div class="box"><span class="o">✻</span> <span class="h">Claude Code, technically</span>\n<span class="dim">model: Qwen Coder, on a rented 48 GB GPU</span></div>',
        f'<div class="you">&gt; can I use Claude Code?</div>', ''.join(f'<div class="ai"><span class="o">●</span><span>{e(p)}</span></div>' for p in t['points']),
        '<div class="ai"><span class="o">✻</span><span class="o">Thinking… (10 tokens/s, 3 if you keep talking)</span></div>')
    return css + """.box{border:1px solid #d97757;border-radius:8px;padding:10px 16px;margin:10px 0 14px}.o{color:#d97757}
    .you{color:#a9b1d6;background:#24283b;padding:6px 12px;margin-bottom:12px}.ai{display:flex;gap:12px;margin-top:8px}""", body


# ---- the others -------------------------------------------------------------------------------------------------------
def bodacc():
    """The client gets an Excel file, so the card is one."""
    t = TEXT['bodacc']
    rows = [('records', '318,962', ''), ('model', 'if / else', ''), ('speed', '17x', 'ok')]
    body = ''.join(f'<tr><th>{i + 2}</th><td class="a">{a}</td><td class="n {c}">{b}</td><td>{e(p)}</td></tr>' for i, ((a, b, c), p) in enumerate(zip(rows, t['points'])))
    return """.card{background:#fff;color:#1f1f1f;font-family:Carlito,Calibri,'Liberation Sans',sans-serif;font-size:18px}
    .top{background:#107c41;color:#fff;padding:10px 18px;display:flex;justify-content:space-between;font-size:16px}
    .fx{display:flex;gap:14px;padding:8px 18px;border-bottom:1px solid #d4d4d4;color:#444;font-size:16px}.fx i{color:#107c41;font-weight:700}
    table{border-collapse:collapse;width:100%;table-layout:fixed}td,th{border:1px solid #d4d4d4;padding:9px 12px;text-align:left;vertical-align:top}
    th{background:#f3f3f3;color:#616161;font-weight:400;text-align:center;padding:9px 4px}.hd td{background:#e2f0e8;font-weight:700}
    .n{text-align:right;font-weight:700;white-space:nowrap;font-size:21px}.ok{background:#c6efce;color:#006100}
    .tabs{display:flex;background:#f3f3f3;padding:0 18px;font-size:15px;color:#616161}.tabs b{background:#fff;color:#107c41;border-bottom:3px solid #107c41;padding:7px 16px}.tabs span{padding:7px 16px}
    @media(max-width:600px){.a{width:0!important}td.a,th.a{padding:0;border:0;font-size:0}.n{font-size:18px}.fx span{white-space:nowrap}}""", \
        f'<div class="top"><b>bodacc_export.xlsx</b></div><div class="fx"><i>fx</i><span>=IF(company="in trouble", "say so", "carry on")</span></div>' \
        f'<table><tr><th style="width:42px"></th><th class="a" style="width:110px">A</th><th style="width:116px">B</th><th>C</th></tr><tr class="hd"><th>1</th><td class="a">what</td><td>how much</td><td>so what</td></tr>' \
        f'{body}</table><div class="tabs"><b>Scores</b><span>Errors (0)</span></div>'


def irlab():
    """A real run: CISI query 30 with TF-IDF, scores from TFIDFRetriever, ticks from the collection's relevance judgments."""
    hits = [('31.05', 1, 'Cardiovascular Serial Literature: Characteristics, Productive <b>Journals</b>, and Abstracting/Indexing Coverage', 'Frick, Ginski'),
            ('20.57', 1, 'The Use Patterns of Physics <b>Journals</b> in a Large Academic Research Library', 'Chen'),
            ('19.64', 1, 'Citation Patterns of the Cardiovascular Serial Literature', 'McMurtray, Ginski'),
            ('17.95', 0, 'Analysis of Recorded Biomedical Book and <b>Journal</b> Use in the Yale Medical Library', 'Stangl, Kilgour')]
    res = ''.join(f'<li><div class="s">{s}</div><div><p class="t">{h}</p><p class="a">{a} <span class="{"ok" if k else "no"}">{"✓ relevant" if k else "✗ not relevant, nobody is perfect"}</span></p></div></li>' for s, k, h, a in hits)
    return """.card{background:linear-gradient(135deg,#fff,#eceef0 70%,#dfe1e4);color:#10151c;padding:24px 28px}
    .q{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid #c3c8ce;border-radius:28px;padding:11px 20px;box-shadow:0 2px 8px #10151c1a;font-size:18px}
    .m{color:#5b6470;font-size:14.5px;margin:12px 4px 4px}.grid{display:grid;grid-template-columns:1.25fr 1fr;gap:26px}
    .hits li{display:flex;gap:14px;padding:9px 0;border-bottom:1px solid #d5d9dd}.hits li:last-child{border:0}.s{font:700 15px/1.6 'JetBrains Mono',monospace;color:#5b6470}
    .t{color:#1a3fa8;font-size:16.5px;line-height:1.35}.a{font-size:14px;color:#5b6470;margin-top:2px}.ok{color:#12753a;font-weight:700}.no{color:#b3261e;font-weight:700}
    .side{background:#10151c;color:#f4f5f6;border-radius:12px;padding:16px 20px;margin-top:10px;align-self:start}.side h3{font-size:16px;margin-bottom:8px;color:#aeb6c0;font-weight:400}.side li{padding:7px 0;line-height:1.4;font-size:16px}.side li+li{border-top:1px solid #333b45}
    @media(max-width:600px){.grid{grid-template-columns:1fr;gap:10px}.card{padding:20px}}""", \
        '<div class="q"><svg width="20" height="20" fill="none" stroke="#5b6470" stroke-width="2.4"><circle cx="8" cy="8" r="6"/><path d="M13 13l6 6"/></svg>information dissemination by journals and periodicals</div>' \
        '<p class="m">1,460 documents, ranked by TF-IDF. 9 of the top 10 are relevant, according to the benchmark.</p>' \
        f'<div class="grid"><ul class="hits">{res}</ul><div class="side"><h3>About this search engine</h3><ul>{each("irlab")}</ul></div></div>'


def gta():
    """A game's pause menu. Four states: the cursor goes down the missions and Jason answers each one."""
    t = TEXT['gta']
    replies = ('Yeah.', 'Ok.', 'Yeah, ok.', '👍')
    palm = '<g transform="translate({},{}) scale({})"><path d="M0 0q7-62 1-120l5-1q8 60 3 121z"/><path d="M3-120q-34-26-60 8 30-14 60-8zM3-120q-46-4-54 38 20-32 54-38zM3-120q34-26 60 8-30-14-60-8zM3-120q46-4 54 38-20-32-54-38zM3-120q-10-32-38-34 26 10 38 34zM3-120q10-32 38-34-26 10-38 34z"/></g>'
    city = ''.join(f'<rect x="{x}" y="{200 - h}" width="{w}" height="{h}"/>' for x, w, h in ((0, 46, 70), (50, 30, 112), (84, 54, 58), (144, 26, 136), (174, 44, 84), (224, 60, 50), (290, 28, 120), (322, 50, 76), (380, 34, 104), (420, 70, 46), (496, 30, 128), (530, 48, 88), (584, 26, 60), (616, 40, 116), (660, 60, 66), (726, 30, 142), (760, 46, 80), (812, 68, 54)))
    scene = '<svg class="scene" viewBox="0 0 880 200" preserveAspectRatio="xMidYMax slice"><g fill="#2a0f4a" opacity=".55">' + city + '</g><g fill="#160726">' + palm.format(40, 200, 1.1) + palm.format(590, 200, .9) + palm.format(850, 200, 1.25) + '</g></svg>'
    radar = '<svg class="radar" viewBox="0 0 120 120"><circle cx="60" cy="60" r="56" fill="#26313c"/><g stroke="#8593a0" stroke-width="6" fill="none"><path d="M14 38h92M8 78h104M38 10v100M82 10v100"/></g><path d="M38 104V78h44V38h18" fill="none" stroke="#ff5fa8" stroke-width="6"/><path d="M38 92l8 18-8-5-8 5z" fill="#fff"/><circle cx="100" cy="38" r="7" fill="#ffd34d"/><circle cx="60" cy="60" r="56" fill="none" stroke="#0b0414" stroke-width="6"/></svg>'
    stats = ''.join(f'<p><span>{a}</span><i><u style="width:{w}%"></u></i><b>{b}</b></p>' for a, b, w in (('Lines of Python', '19,000', 95), ('Views', '600k', 86), ('Agent tools', '105', 70), ('Saying "Grand"', '0', 0), ('Still interested', 'no', 0)))
    css = """.card{background:linear-gradient(180deg,#1d0b3b 0%,#5b2080 34%,#d4497f 68%,#ff9d62 100%);color:#fff;font-family:Montserrat,'Liberation Sans',sans-serif;font-size:15.5px;font-weight:500}
    .scene{position:absolute;left:0;bottom:0;width:100%;height:230px}.in{position:relative;padding:22px 26px 0}
    .top{display:flex;justify-content:space-between;align-items:flex-start}h2{font:900 italic 44px/.92 Montserrat;letter-spacing:-2px;text-transform:uppercase;color:#ffd27a}
    .hud{text-align:right;font-weight:800;line-height:1.35;white-space:nowrap}.hud .st{font-size:21px;letter-spacing:2px;color:#fff}.hud .st i{color:#ffffff4d;font-style:normal}.hud .cash{font-size:23px;color:#8ff0a4}
    .tabs{display:grid;grid-template-columns:repeat(6,1fr);gap:3px;margin-top:16px;font-weight:700;font-size:14px;text-transform:uppercase}.tabs span{background:#0b0414bf;padding:9px 0;text-align:center;border-top:4px solid transparent}.tabs .on{background:#fff;color:#14082a;border-color:#ff5fa8}
    .g{display:grid;grid-template-columns:1fr 262px;gap:16px}
    li{background:#0b0414a6;padding:10px 14px;margin-top:3px;display:flex;gap:12px;line-height:1.38;align-items:center}li b{font-size:12px;width:62px;flex:none;color:#ffd27a;text-transform:uppercase}li.on{background:#fff;color:#14082a}li.on b{color:#b8125f}
    .low{display:flex;gap:16px;align-items:center;background:#0b0414bf;margin-top:3px;padding:12px 16px}.radar{width:112px;flex:none}.stats{flex:1}.stats p{display:grid;grid-template-columns:128px 1fr 54px;gap:10px;align-items:center;font-size:14px;line-height:1.65}.stats i{height:8px;background:#ffffff33}.stats u{display:block;height:8px;background:#ff5fa8}.stats b{text-align:right}
    .who{position:relative;min-height:440px}.who img{position:absolute;bottom:0;left:16px;width:228px}.say{position:absolute;right:0;top:14px;background:#fff;color:#14082a;font-weight:800;font-size:25px;padding:12px 22px;border-radius:26px}.say::after{content:'';position:absolute;left:38px;bottom:-15px;border:9px solid transparent;border-top-color:#fff;border-left-color:#fff}
    .keys{position:relative;display:flex;gap:22px;align-items:center;background:#0b0414;padding:10px 26px;font-size:14px;font-weight:600}.keys b{display:inline-grid;place-items:center;width:23px;height:23px;border-radius:50%;margin-right:7px;color:#0b0414}.keys em{margin-left:auto;font-style:normal;font-weight:800;color:#ffd27a;text-transform:uppercase}
    @media(max-width:600px){.in{padding:18px 16px 0}h2{font-size:31px;letter-spacing:-1px}.hud{font-size:13px}.hud .st{font-size:15px;letter-spacing:0}.hud .cash{font-size:17px}.tabs{grid-template-columns:repeat(4,1fr)}.tabs span:nth-child(n+5){display:none}.g{grid-template-columns:1fr}.who{min-height:300px;margin-top:-4px}.who img{width:215px;left:12px}.say{right:20px;top:34px}.low{padding:12px}.radar{width:88px}.low{gap:12px}.stats p{grid-template-columns:108px 1fr 48px;gap:8px;font-size:13px}.keys{padding:10px 16px;gap:14px;font-size:13px}.keys .x{display:none}}"""
    states = []
    for on, reply in enumerate(replies):
        missions = ''.join(f'<li class="{"on" if i == on else ""}"><b>{"passed" if i < 2 else "failed"}</b><span>{e(p)}</span></li>' for i, p in enumerate(t['points']))
        states.append(f'{scene}<div class="in"><div class="top"><h2>Paused</h2><div class="hud"><div>omarbounawarapy</div><div class="st">★★★<i>★★</i></div><div class="cash">600,000 views</div></div></div>'
                      '<div class="tabs"><span>Map</span><span class="on">Brief</span><span>Stats</span><span>Settings</span><span>Game</span><span>Online</span></div>'
                      f'<div class="g"><div><ul>{missions}</ul><div class="low">{radar}<div class="stats">{stats}</div></div></div>'
                      f'<div class="who"><img src="{(SRC / "clips/jason.png").as_uri()}"><div class="say">{reply}</div></div></div></div>'
                      f'<div class="keys"><span><b style="background:#7ddc7a">A</b>Select</span><span><b style="background:#ff7272">B</b>Back</span><span class="x"><b style="background:#ffd34d">Y</b>Play GTA 6 instead</span></div>')
    return css, states


def music():
    """A lyrics screen: one state for each line that is being sung."""
    t = TEXT['music']
    lines = t['points']
    icon = lambda d, size=22, color='#fff': f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="{color}"><path d="{d}"/></svg>'
    css = """.card{background:#66716a;color:#fff;font-family:Montserrat,'Liberation Sans',sans-serif}.main{display:grid;grid-template-columns:340px 1fr;gap:30px;padding:28px 28px 26px;align-items:center}
    .gif{width:340px;height:340px}.art h2{font:800 27px/1.15 Montserrat;letter-spacing:-.5px;margin-top:16px}.art p{font-weight:600;font-size:15px;margin-top:3px}.art small{display:inline-block;background:#fff;color:#39423c;border-radius:3px;padding:1px 7px;font-weight:700;font-size:13px;margin-top:10px}
    .lyr p{font-weight:800;font-size:20.5px;line-height:1.28;letter-spacing:-.4px;color:#0d120f;margin-bottom:14px}.lyr .past{color:#d6ddd8}.lyr .on{color:#fff}.lyr p:last-child{margin:0}
    .bar{background:#121212;padding:12px 24px;display:grid;grid-template-columns:1fr 2fr 1fr;align-items:center;gap:18px;font-size:13px;font-weight:600}.ctl{display:flex;justify-content:center;gap:22px;align-items:center}.pl{width:34px;height:34px;border-radius:50%;background:#fff;display:grid;place-items:center}
    .tm{display:flex;gap:10px;align-items:center;color:#b3b3b3;margin-top:6px;font-size:12px}.ln{flex:1;height:4px;border-radius:2px;background:#4d4d4d}.ln i{display:block;height:4px;background:#1ed760;border-radius:2px}.now small{display:block;color:#b3b3b3;font-size:12px}.r{display:flex;justify-content:flex-end;gap:16px}
    @media(max-width:600px){.main{grid-template-columns:1fr;gap:22px;padding:20px}.gif{width:400px;height:400px}.lyr p{font-size:22px}.bar{grid-template-columns:1fr;padding:12px 20px 16px}.now,.r{display:none}}"""
    states = []
    for on in range(len(lines)):
        lyrics = ''.join(f'<p class="{"past" if i < on else "on" if i == on else ""}">{e(p)}</p>' for i, p in enumerate(lines))
        sec = 8 + on * 31
        states.append(f'<div class="main"><div class="art"><div class="gif"></div><h2>The first track</h2><p>omarbounawarapy</p></div><div class="lyr">{lyrics}</div></div>'
                      f'<div class="bar"><div class="now">The first track<small>not skipped yet</small></div><div><div class="ctl">{icon("M17 3l5 4-5 4V8h-2l-9 9H2v-2h3l9-9h3zM2 6h4l3 3-1.500 1.500L5 8H2zm15 7l5 4-5 4v-3h-3l-3-3 1.500-1.500L15 16h2z", 20, "#1ed760")}{icon("M5 4h3v16H5zM20 4v16L9 12z")}'
                      f'<span class="pl">{icon("M6 4h4v16H6zM14 4h4v16h-4z", 18, "#000")}</span>{icon("M16 4h3v16h-3zM4 4v16l11-8z")}{icon("M7 6h10v3l5-4-5-4v3H5v8h2zm10 12H7v-3l-5 4 5 4v-3h12v-8h-2z", 20, "#b3b3b3")}</div>'
                      f'<div class="tm">{sec // 60}:{sec % 60:02}<div class="ln"><i style="width:{sec / 1.9:.0f}%"></i></div>3:10</div></div><div class="r">{icon("M12 21C5 15 2 12 2 8a5 5 0 0 1 10-2 5 5 0 0 1 10 2c0 4-3 7-10 13z", 20, "#1ed760")}</div></div>')
    return css, states


def sysdoc():
    """A medical chart: the patient is the laptop."""
    beat = 'l20,0 6,-8 6,8 12,0 5,10 8,-46 9,60 6,-24 14,0 8,-10 9,10 17,0'
    return """.card{background:#fbfaf5;color:#1d2b36;padding:22px 28px}
    .g{display:grid;grid-template-columns:300px 1fr;gap:24px}
    .mon{background:#06151b;border-radius:10px;padding:14px 16px;color:#7ef0b2;font-family:'JetBrains Mono',monospace}.mon p{display:flex;justify-content:space-between;font-size:16px}.mon b{font-size:19px}.mon .old{color:#ffb4a8}.mon svg{display:block;width:100%;margin:6px 0}
    li{padding:10px 0;border-bottom:1px dashed #b9c7cf;line-height:1.45}li::before{content:'Rx ';color:#0e7490;font-weight:700;font-style:italic}li:last-child{border:0}
    @media(max-width:600px){.g{grid-template-columns:1fr;gap:8px}.card{padding:20px}}""", \
        f'<div class="g"><div class="mon"><p><span>BOOT</span></p><svg viewBox="0 0 260 70"><path d="M0,44{beat}{beat}" fill="none" stroke="#7ef0b2" stroke-width="2.5"/></svg>' \
        f'<p class="old"><span>admitted</span><b>3 min 21 s</b></p><p><span>today</span><b>2 min 12 s</b></p></div><ul>{each("sysdoc")}</ul></div>'


def merged():
    """A review queue: each state opens one of the four pull requests. The diff lines are from the merged diffs."""
    t = TEXT['merged']
    prs = (('scrapy', '6 Oct 2026', 'docs/deploy.rst', 65, 0, ('+[Service]', '+User=scrapyd', '+ExecStart=/usr/local/bin/scrapyd --pidfile=', '+Restart=on-failure', '+RestartSec=30')),
           ('crawl4ai', '12 Oct 2026', 'crawl4ai/async_configs.py', 33, 3, (' return ProxyConfig(', '-    username=username,', '-    password=password,', '+    username=unquote(username),', '+    password=unquote(password),')),
           ('terrier', '14 Oct 2026', 'doc/trec_examples.md', 106, 11, ('--   [WT2G](http://ir.dcs.gla.ac.uk/wiki/Terrier/WT2G)', '+### Disks 1 & 2', '+```properties', '+#skip indexing some tags for these corpora', '+TrecDocTags.process=TEXT,TITLE,HEAD,HL')),
           ('stormcrawler', '20 Oct 2026', 'URLPartitionerBolt.java', 90, 10, (' u = URLUtil.toURL(url);', '-// dot) get the same partition key as the one', '+// dot, punycode) get the same partition key', '-host = URLUtil.getCanonicalHost(u);', '+host = URLUtil.getASCIICanonicalHost(u);')))
    css = """.card{background:#fff;color:#1f2328;font-family:Geist,sans-serif;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
    li{display:grid;grid-template-columns:40px 1fr;gap:14px;padding:15px 18px 15px 22px;border-bottom:1px solid #d1d9e0;font-size:15.5px;line-height:1.42;align-items:start}li:last-child{border:0}li.on{background:#ddf4ff}li img{width:40px;height:40px;border-radius:9px;border:1px solid #d1d9e0}li b{display:block;font-size:17px}
    .d{border-left:1px solid #d1d9e0;background:#f6f8fa;padding:22px;display:flex;flex-direction:column}.m{display:flex;align-items:center;gap:12px;font-size:15px;color:#59636e}.m span{display:inline-flex;align-items:center;gap:7px;background:#8250df;color:#fff;font-weight:600;padding:6px 14px;border-radius:20px}.m svg{width:17px;height:17px}
    .f{margin-top:18px;border:1px solid #d1d9e0;border-radius:8px;overflow:hidden;background:#fff}.fh{display:flex;justify-content:space-between;gap:10px;padding:10px 14px;background:#f6f8fa;border-bottom:1px solid #d1d9e0;font-size:14px;font-weight:600}.m i{font-style:normal;font-weight:600;margin-left:auto}.m u{color:#1a7f37;text-decoration:none}.m s{color:#c0222b;text-decoration:none;margin-left:8px}
    pre{font:13px/2.9 'JetBrains Mono',monospace;margin:0;padding:0 12px;white-space:pre;overflow:hidden}.a{background:#dafbe1}.x{background:#ffebe9}.n{margin-top:auto;padding-top:16px;color:#59636e;font-size:14.5px}
    @media(max-width:600px){.card{grid-template-columns:minmax(0,1fr)}.d{border-left:0;border-top:1px solid #d1d9e0;padding:18px 16px}li{padding:13px 16px}pre{font-size:12.5px;line-height:2.1}}"""
    states = []
    for on, (_, day, file, plus, minus, lines) in enumerate(prs):
        rows = ''.join(f'<li class="{"on" if i == on else ""}"><img src="{(ROOT / f"assets/contributed-to/logo-{prs[i][0]}.png").as_uri()}"><div><b>{e(x.split(": ", 1)[0])}</b>{e(x.split(": ", 1)[1])}</div></li>' for i, x in enumerate(t['points']))
        diff = ''.join(f'<pre class="{dict([("+", "a"), ("-", "x")]).get(x[0], "")}">{e(x)}</pre>' for x in lines)
        states.append(f'<ul>{rows}</ul><div class="d"><div class="m"><span>{svg("git-merge")}Merged</span>{day}<i><u>+{plus}</u><s>−{minus}</s></i></div><div class="f"><div class="fh">{e(file)}</div>{diff}</div><div class="n">Pull request {on + 1} of 4</div></div>')
    return css, states


DRAWN = {f.__name__: f for f in (bodacc, invoice, irlab, songfetch, gta, music, sysdoc, qwen, merged)}


def build_real_ui(work):
    """Build scripts/cards/ in a temporary folder, so nothing is written in the other repos."""
    src = work / 'src'
    shutil.copytree(SRC, src)
    for css in src.glob('*.css'):
        css.write_text(css.read_text().replace('@SRC@', str(PROJECTS)))
    (src / 'node_modules').symlink_to(PROJECTS / 'gsongfetch/web/node_modules')
    done = subprocess.run(['node_modules/.bin/vite', 'build', '--logLevel', 'warn'], cwd=src, timeout=50,
                          env={**os.environ, 'PROJECTS': str(PROJECTS)}, capture_output=True, text=True)
    if done.returncode:
        sys.exit(done.stdout + done.stderr)
    return src / 'dist'


def animate(shots, clip, dest):
    """Show each state for 2 seconds, with the clip where the card is magenta."""
    n = len(shots)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-framerate', '1/2', '-i', shots[0].with_name(shots[0].name.replace('-0.png', '-%d.png'))]
    hold = 'tpad=stop_mode=clone:stop_duration=2'
    graph = f'[0]{hold},fps=2'
    if clip:
        box = subprocess.run(['magick', shots[0], '-alpha', 'off', '-fuzz', '3%', '-fill', 'black', '+opaque', '#ff00ff', '-format', '%@', 'info:'],
                             check=True, capture_output=True, text=True).stdout
        bw, bh, x, y = map(int, re.match(r'(\d+)x(\d+)\+(\d+)\+(\d+)', box).groups())
        cmd += ['-stream_loop', '-1', '-i', clip]
        graph = f'[1]fps=8,scale={bw + 4}:{bh + 4}:flags=lanczos[g];[0]{hold},fps=8[c];[c][g]overlay={x - 2}:{y - 2}'
    subprocess.run([*cmd, '-filter_complex', graph, '-c:v', 'libwebp_anim', '-loop', '0', '-quality', '75', '-compression_level', '4', '-t', str(2 * n), dest], check=True, timeout=110)


def shoot(name, size, pages, work):
    """Photograph the states side by side, then cut them apart."""
    width, n, shot = WIDTHS[size], len(pages), work / f'{name}{size}.png'
    frame = pages[0].with_name(f'{name}{size}-frame.html')
    frame.write_text('<body style="margin:0;background:transparent;display:flex">' + ''.join(f'<iframe src="{p.name}" style="border:0;flex:none;width:{width}px;height:2000px"></iframe>' for p in pages))
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', f'--user-data-dir={work}/chrome-{name}{size}', '--hide-scrollbars',
                    '--allow-file-access-from-files', '--default-background-color=00000000', '--force-device-scale-factor=2',
                    f'--window-size={max(500, n * width)},2000', '--virtual-time-budget=6000', f'--screenshot={shot}', frame.as_uri()],
                   check=True, capture_output=True, timeout=60)
    high = int(subprocess.run(['magick', shot, '-crop', f'{2 * width}x4000+0+0', '+repage', '-format', '%@', 'info:'], check=True, capture_output=True, text=True).stdout.split('x')[1].split('+')[0])
    links = len(TEXT[name]['links'])
    body = high - 2 * FOOT if links > 1 else high
    shots = [work / f'{name}{size}-{i}.png' for i in range(n)]
    for i, path in enumerate(shots):
        subprocess.run(['magick', shot, '-crop', f'{2 * width}x{body}+{2 * width * i}+0', '+repage', '-strip', path], check=True)
    if links > 1:
        part = 2 * width // links
        for i in range(links):
            subprocess.run(['magick', shot, '-crop', f'{part}x{2 * FOOT}+{part * i}+{body}', '+repage', '-strip', OUT / f'{name}-link-{i + 1}{size}.png'], check=True)
    if n > 1:
        animate(shots, SRC / 'clips' / CLIPS[name] if name in CLIPS else None, OUT / f'{name}{size}.webp')
    else:
        shutil.copy(shots[0], OUT / f'{name}{size}.png')


def picture(name, ext, width, alt):
    path = f'assets/projects/cards/{name}'
    return f'<picture><source media="(max-width: 600px)" srcset="{path}-phone.{ext}" /><img src="{path}.{ext}" width="{width}" align="top" alt="{html.escape(alt)}" /></picture>'


def write_readme():
    readme = ROOT / 'README.md'
    s = readme.read_text()
    for name, t in TEXT.items():
        alt = f'{t["title"]} ({t["tag"]}). {t["lead"]} ' + ' '.join(p.rstrip('.') + '.' for p in t['points'])
        card = picture(name, 'webp' if name in ANIMATED else 'png', '100%', alt)
        links = t['links']
        if links:
            card = f'<a href="{links[0]["url"]}">{card}</a>'
        if len(links) > 1:
            card += ''.join(f'<a href="{x["url"]}">{picture(f"{name}-link-{i}", "png", f"{100 // len(links)}%", x["label"] + " " + x["where"])}</a>' for i, x in enumerate(links, 1))
        s = re.sub(rf'(<!-- card {name} -->\n).*?(\n<!-- /card -->)', lambda m: f'{m[1]}<p>{card}</p>{m[2]}', s, flags=re.S)
    plain = ''.join(f'**{t["title"]}:** {t["lead"]}\n\n' + ''.join(f'- {p}\n' for p in t['points']) + '\n' for t in TEXT.values()).replace('$', '<span>$</span>')
    s = re.sub(r'(<!-- text -->\n).*?(\n<!-- /text -->)', lambda m: f'{m[1]}<details>\n<summary>All the cards as plain text</summary>\n\n{plain}</details>{m[2]}', s, flags=re.S)
    readme.write_text(s)


OUT.mkdir(parents=True, exist_ok=True)
names = sys.argv[1:] or list(TEXT)
with tempfile.TemporaryDirectory() as t:
    work = Path(t)
    dist = build_real_ui(work) if set(names) & set(REAL_UI) else None
    jobs = []
    for n in names:
        if n in REAL_UI:
            page = dist / f'{n}.html'
            page.write_text(page.read_text().replace('<div id="root"></div>', framed(n, '<div id="root"></div>')))
            pages = [page]
        else:
            css, states = DRAWN[n]()
            pages = []
            for i, body in enumerate(states if isinstance(states, list) else [states]):
                pages.append(work / f'{n}-{i}.html')
                pages[-1].write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}{css}</style>' + framed(n, f'<div class="card">{body}</div>'))
        jobs += [(n, size, pages, work) for size in WIDTHS]
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda job: shoot(*job), jobs))
write_readme()
